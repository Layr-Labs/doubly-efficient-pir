"""Offline fixtures test accounting/plumbing, never mathematical truth."""
import copy
from fractions import Fraction
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from llm_verifier import pipeline
from llm_verifier.artifacts import intake_snapshot, seal
from llm_verifier.config import load_config
from llm_verifier.errors import VerifierError
from llm_verifier.files import write_json
from llm_verifier.jsonutil import canonical, sha
from llm_verifier.provider import HttpResponse, HttpTransport
from llm_verifier.simulation import ScriptedProvider

from complexity_bounds import normalize, index, compare, encoded, rational
from pir_admission import admit, inspect_files, RESOURCES
from export_metrics import export, projection

ROOT = Path(__file__).resolve().parents[1]


def atom(op, numerator=1, denominator=1):
    return {'op':op, 'power': encoded(Fraction(numerator, denominator))}


def fixture_files(*, research=False):
    # Arbitrary inert statements: a mocked verdict is NOT a proof of existence.
    pairs = [(Fraction(3,4), 2), (1,2), (Fraction(4,5),0), (2,0), (Fraction(9,10),7), (Fraction(4,5),1)]
    resources, claims = [], []
    for name, (a,b) in zip(RESOURCES, pairs):
        resources.append({'resource':name, 'bound':{'op':'product','args':[atom('n',a),atom('log',b)]}})
        claims.append({'statement':f'INERT FIXTURE ONLY: jointly {name}(n)=O(n^({a}) log2(n)^({b})); not a proof.',
                       'score':encoded(Fraction(a)), 'evidence':['proof.md','bounds.json']})
    bounds = {'version':1, 'kind':'construction', 'resources':resources, 'constant_probe_bound':None}
    if research:
        bounds={'version':1, 'kind':'research'}
        claims=['INERT FIXTURE ONLY: an unscored research claim.']
    manifest={'version':1,'title':'Inert test fixture','claims':claims,'experiments':[]}
    return {'submission.json':json.dumps(manifest),'bounds.json':json.dumps(bounds),
            'proof.md':'Inert fixture, not mathematical evidence.'}


def records(files):
    return {p:{'text':text,'size':len(text.encode()),'sha256':sha(text.encode())} for p,text in files.items()}


def check(files):
    limits=load_config(ROOT,'verifier.json','submission')['config']['limits']
    return inspect_files(records(files),limits)


def dossier(*, research=False, invalid=False, fields=None, simulation=False, change=None):
    effective=load_config(ROOT,'verifier.json','submission')
    if fields is not None:
        effective['evaluation']['fields']=fields
    files=fixture_files(research=research)
    if change:
        change(files)
    with tempfile.TemporaryDirectory() as temporary:
        candidate=Path(temporary).resolve()
        for p,text in files.items():
            (candidate/p).write_text(text)
        intake=intake_snapshot(effective,candidate)
    initial=pipeline.execute(intake)  # Empty plan, no Docker or candidate execution.
    judgment={'valid':not invalid,'scores':None,'reason':'Inert offline test only.',
              'evidence_refs':['source:proof.md'],'review_standard':effective['config']['review_standard']}
    decision={'kind':'judgment','judgment':judgment,'requests':[]}
    if simulation:
        review=pipeline.review(intake,initial,provider=ScriptedProvider(effective['config']['provider'],decision))
    else:
        # Mock the network boundary. No production escape hatch or API call.
        body={'id':'fixture','object':'chat.completion','model':'fixture-model','choices':[{
              'finish_reason':'stop','message':{'role':'assistant','content':json.dumps(decision)}}]}
        with patch.dict('os.environ',{'OPENAI_API_KEY':'fixture-not-a-key'}), patch.object(
                HttpTransport,'request',return_value=HttpResponse(200,canonical(body))):
            review=pipeline.review(intake,initial)
    return pipeline.dossier(intake,initial,review)


class BoundsTests(unittest.TestCase):
    def test_index_examples_and_ties(self):
        self.assertEqual(index(normalize(atom('n',41,50))), Fraction(41,50))
        self.assertEqual(index(normalize(atom('log',7))),0)
        self.assertEqual(index(normalize({'op':'one'})),0)
        with_log={'op':'product','args':[atom('n',1,2),atom('log',3)]}
        self.assertEqual(index(normalize(with_log)),Fraction(1,2))
        self.assertEqual(compare(atom('n',1,2),with_log),-1)
        self.assertEqual(compare(atom('n',41,50),atom('n',3,4)),1)

    def test_sums_and_quotients(self):
        expression={'op':'quotient','numerator':{'op':'sum','args':[
            atom('n',2), {'op':'product','args':[atom('n',2),atom('log',-3)]}]},
            'denominator':atom('n',3,2)}
        self.assertEqual(normalize(expression),(Fraction(1,2),0))
        self.assertEqual(compare(expression,atom('n',1,2)),0)
        self.assertEqual(normalize({'op':'sum','args':[atom('log',100),atom('n',1,1000)]}),
                         (Fraction(1,1000),0))

    def test_reject_noncanonical_rationals(self):
        for value in ({'numerator':'2','denominator':'4'}, {'numerator':'-0','denominator':'1'},
                      {'numerator':1,'denominator':'2'}, {'numerator':'1','denominator':'0'},
                      {'numerator':'01','denominator':'1'}, {'numerator':'10001','denominator':'1'}):
            with self.subTest(value=value), self.assertRaises(VerifierError):
                rational(value)

    def test_unsupported_and_bounded_grammar(self):
        expr={'op':'one'}
        for _ in range(18):
            expr={'op':'product','args':[expr,{'op':'one'}]}
        for bad in ('n^0.75',{'op':'n','power':'0.75'}, {'op':'exp','power':atom('log',1,2)},
                    {'op':'one','extra':0}, {'op':'sum','args':[]}, expr):
            with self.subTest(value=str(bad)[:60]), self.assertRaises(VerifierError):
                normalize(bad)


class AdmissionTests(unittest.TestCase):
    def test_research_is_unscored(self):
        receipt=check(fixture_files(research=True))
        self.assertEqual(receipt['kind'],'research')
        self.assertFalse(receipt['score_eligible_after_review'])
        self.assertFalse(receipt['mathematical_acceptance'])

    def test_construction_format_does_not_accept_math(self):
        receipt=check(fixture_files())
        self.assertTrue(receipt['score_eligible_after_review'])
        self.assertFalse(receipt['mathematical_acceptance'])
        self.assertEqual(receipt['resources']['T']['growth_index'],encoded(Fraction(3,4)))

    def test_claim_score_tampering(self):
        for resource in ('T','U'):
            files=fixture_files(); m=json.loads(files['submission.json'])
            m['claims'][RESOURCES.index(resource)]['score']=encoded(Fraction(0))
            files['submission.json']=json.dumps(m)
            with self.subTest(resource=resource), self.assertRaisesRegex(VerifierError,'index_mismatch_' + resource):
                check(files)

    def test_caps_use_full_envelope(self):
        for resource,bound,score,error in (
            ('S',{'op':'product','args':[atom('n'),atom('log',3)]},1,'storage_cap'),
            ('C',atom('n',91,100),Fraction(91,100),'online_cap_C'),
            ('U',atom('n'),1,'online_cap_U'),
            ('L',atom('n'),1,'online_cap_L'),
            ('P',atom('n',4),4,'preprocessing_cap')):
            files=fixture_files(); b=json.loads(files['bounds.json']); m=json.loads(files['submission.json'])
            i=RESOURCES.index(resource); b['resources'][i]['bound']=bound; m['claims'][i]['score']=encoded(Fraction(score))
            files['bounds.json']=json.dumps(b); files['submission.json']=json.dumps(m)
            with self.subTest(resource=resource),self.assertRaisesRegex(VerifierError,error):
                check(files)

    def test_zero_index_is_not_constant_probes(self):
        files=fixture_files(); b=json.loads(files['bounds.json']); m=json.loads(files['submission.json'])
        b['resources'][0]['bound']=atom('log',7); m['claims'][0]['score']=encoded(Fraction(0))
        b['constant_probe_bound']=10
        files['bounds.json']=json.dumps(b); files['submission.json']=json.dumps(m)
        with self.assertRaisesRegex(VerifierError,'constant_probe_bound'):
            check(files)
        b['constant_probe_bound']=None; files['bounds.json']=json.dumps(b)
        self.assertIsNone(check(files)['constant_probe_bound'])
        b['resources'][0]['bound']={'op':'one'}; b['constant_probe_bound']=10; files['bounds.json']=json.dumps(b)
        self.assertEqual(check(files)['constant_probe_bound'],10)

    def test_research_cannot_smuggle_numeric_claim(self):
        files=fixture_files(); files['bounds.json']='{"version":1,"kind":"research"}'
        with self.assertRaisesRegex(VerifierError,'research_string_claims'):
            check(files)

    def test_all_six_bounds_and_evidence_required(self):
        for mutate in ('drop_claim','drop_bound','swap','evidence'):
            files=fixture_files(); b=json.loads(files['bounds.json']); m=json.loads(files['submission.json'])
            if mutate=='drop_claim': m['claims'].pop()
            elif mutate=='drop_bound': b['resources'].pop()
            elif mutate=='swap': b['resources'][0],b['resources'][1]=b['resources'][1],b['resources'][0]
            else: m['claims'][0]['evidence']=['proof.md']
            files['bounds.json']=json.dumps(b); files['submission.json']=json.dumps(m)
            with self.subTest(mutation=mutate),self.assertRaises(VerifierError):
                check(files)

    def test_paths_and_duplicate_json_are_rejected(self):
        files=fixture_files(); m=json.loads(files['submission.json'])
        m['claims'][0]['evidence']=['../proof.md']; files['submission.json']=json.dumps(m)
        with self.assertRaises(VerifierError): check(files)
        files=fixture_files(); files['bounds.json']='{"version":1,"version":1,"kind":"research"}'
        with self.assertRaises(VerifierError): check(files)

    def test_symlink_proof_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary).resolve()
            for name in ('verifier.json','rules.md'):
                (root/name).write_bytes((ROOT/name).read_bytes())
            (root/'submission').mkdir()
            for name,text in fixture_files(research=True).items():
                (root/'submission'/name).write_text(text)
            (root/'submission/proof.md').unlink()
            (root/'submission/proof.md').symlink_to(ROOT/'submission/proof.md')
            with self.assertRaises(VerifierError): admit(root)


class ContractTests(unittest.TestCase):
    def test_imported_yukon_objective_is_preserved(self):
        # Yukon freezes mode, objective identifiers and directions at import.
        track=json.loads((ROOT/'benchmark.json').read_text())['tracks'][0]
        expected=[{'name':'probe_growth','direction':'-'}]
        self.assertEqual(track['mode'],'pareto')
        self.assertEqual(track['objectives'],expected)
        config=load_config(ROOT,'verifier.json','submission')['config']
        self.assertEqual(
            [{key:objective[key] for key in ('name','direction')} for objective in config['objectives']],
            expected)
        display=json.loads((ROOT/'complexity-tab.json').read_text())
        self.assertEqual(display['objective'],expected[0]['name'])


class ExportTests(unittest.TestCase):
    def test_atomic_export_preserves_all_six_resources(self):
        result=projection(dossier())
        self.assertTrue(result['valid'])
        self.assertEqual(result['scores'],[0.9])
        metadata=result['metrics']['pir']
        self.assertEqual(set(metadata['resources']),set(RESOURCES))
        self.assertFalse(metadata['constant_probes_proved'])
        self.assertEqual(metadata['resources']['T']['growth_index'],encoded(Fraction(3,4)))
        self.assertEqual(metadata['resources']['U']['growth_index'],encoded(Fraction(9,10)))
        self.assertIn('proof.md',metadata['resources']['L']['evidence'])

    def test_score_tracks_server_work_independently_of_probes(self):
        for probes,work in ((Fraction(1,2),Fraction(9,10)), (Fraction(3,4),Fraction(17,20))):
            def change(files):
                bounds=json.loads(files['bounds.json']); manifest=json.loads(files['submission.json'])
                for resource,power,log_power in (('T',probes,2),('U',work,7)):
                    i=RESOURCES.index(resource)
                    bounds['resources'][i]['bound']={'op':'product','args':[atom('n',power),atom('log',log_power)]}
                    manifest['claims'][i]['score']=encoded(power)
                    manifest['claims'][i]['statement']=(
                        f'INERT FIXTURE ONLY: jointly {resource}(n)=O(n^({power}) log2(n)^({log_power})); not a proof.')
                files['bounds.json']=json.dumps(bounds); files['submission.json']=json.dumps(manifest)
            with self.subTest(probes=probes,work=work):
                result=projection(dossier(change=change))
                self.assertEqual(result['scores'],[float(work)])
                self.assertEqual(result['metrics']['pir']['resources']['T']['growth_index'],encoded(probes))
                self.assertEqual(result['metrics']['pir']['resources']['U']['growth_index'],encoded(work))

    def test_constant_probe_milestone_is_independent_of_work_score(self):
        def change(files):
            bounds=json.loads(files['bounds.json']); manifest=json.loads(files['submission.json'])
            bounds['resources'][0]['bound']={'op':'one'}
            bounds['constant_probe_bound']=10
            manifest['claims'][0]['score']=encoded(Fraction(0))
            manifest['claims'][0]['statement']='INERT FIXTURE ONLY: jointly T(n)<=10; not a proof.'
            files['bounds.json']=json.dumps(bounds); files['submission.json']=json.dumps(manifest)
        result=projection(dossier(change=change))
        self.assertEqual(result['scores'],[0.9])
        metadata=result['metrics']['pir']
        self.assertTrue(metadata['constant_probes_proved'])
        self.assertEqual(metadata['resources']['T']['growth_index'],encoded(Fraction(0)))
        self.assertEqual(metadata['resources']['U']['growth_index'],encoded(Fraction(9,10)))

    def test_unscored_and_rejected_have_no_metrics(self):
        for options in ({'research':True},{'invalid':True}):
            result=projection(dossier(**options))
            self.assertIsNone(result['scores'])
            self.assertNotIn('metrics',result)

    def test_requested_fields_preserved(self):
        result=projection(dossier(fields={'scores':False,'validity':True}))
        self.assertEqual(set(result),{'valid','reason'})
        result=projection(dossier(fields={'scores':True,'validity':False}))
        self.assertEqual(set(result),{'scores','metrics'})

    def test_simulated_review_cannot_publish(self):
        with self.assertRaisesRegex(VerifierError,'simulation_cannot_publish'):
            projection(dossier(simulation=True))

    def test_export_rechecks_frozen_bounds_even_if_model_accepts(self):
        for resource in ('T','U'):
            def tamper(files):
                m=json.loads(files['submission.json'])
                m['claims'][RESOURCES.index(resource)]['score']=encoded(Fraction(0))
                files['submission.json']=json.dumps(m)
            with self.subTest(resource=resource), self.assertRaisesRegex(VerifierError,'index_mismatch_' + resource):
                projection(dossier(change=tamper))

    def test_resealed_changed_statement_rejected(self):
        record=copy.deepcopy(dossier())
        record['data']['phases'][0]['data']['manifest']['claims'][0]['statement']='O(1)'
        record=seal(record['stage'],record['bindings'],record['data'],record['parents'])
        with self.assertRaises(VerifierError): projection(record)

    def test_stale_score_removed_on_failure(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary).resolve(); source=root/'dossier.json'; output=root/'score.json'
            write_json(source,dossier(simulation=True)); output.write_text('{"scores":[0]}')
            with self.assertRaises(VerifierError): export(source,output)
            self.assertFalse(output.exists())

    def test_export_binds_expected_intake(self):
        record=dossier()
        with patch.dict('os.environ',{'LLMV_EXPECTED_INTAKE':'0'*64}):
            with self.assertRaisesRegex(VerifierError,'unexpected_intake'):
                projection(record)

    def test_export_binds_protected_rules(self):
        record=dossier()
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary).resolve()
            (root/'verifier.json').write_bytes((ROOT/'verifier.json').read_bytes())
            (root/'rules.md').write_text('Different challenge rules.')
            with self.assertRaisesRegex(VerifierError,'protected_contract'):
                projection(record,root)

    def test_export_rejects_previous_scoring_contract(self):
        record=dossier()
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary).resolve()
            config=json.loads((ROOT/'verifier.json').read_text())
            config['objectives'][0]['score_source']['claim']=0
            config['policies']['scoring']['version']='pir-access-v0'
            config['supported_policies']['scoring'][0]['selector']['version']='pir-access-v0'
            (root/'verifier.json').write_text(json.dumps(config))
            (root/'rules.md').write_bytes((ROOT/'rules.md').read_bytes())
            with self.assertRaisesRegex(VerifierError,'protected_contract'):
                projection(record,root)


if __name__ == '__main__':
    unittest.main()
