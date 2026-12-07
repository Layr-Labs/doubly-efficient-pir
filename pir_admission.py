"""Offline PIR format/resource admission, not mathematical acceptance."""
import argparse
from pathlib import Path

from llm_verifier.config import load_config
from llm_verifier.errors import VerifierError
from llm_verifier.files import snapshot, write_json, clear_output
from llm_verifier.jsonutil import digest, keys, loads
from llm_verifier.submission import manifest_from

from complexity_bounds import VERSION, ZERO, encoded, index, normalize, rational

RESOURCES = ('T', 'S', 'C', 'P', 'U', 'L')
POLICY = 'pir-server-work-v1'


def inspect_files(files, limits):
    manifest = manifest_from(files, limits)
    if manifest.get('prior_results'):
        raise VerifierError('pir_self_contained_evidence_required')
    if manifest['experiments'] or manifest.get('checks', []):
        raise VerifierError('pir_proof_only')
    if not {'bounds.json', 'proof.md'} <= files.keys():
        raise VerifierError('pir_bounds_and_proof_required')
    bound_file = loads(files['bounds.json']['text'])
    if type(bound_file) is not dict or type(bound_file.get('version')) is not int or bound_file['version'] != 1:
        raise VerifierError('pir_bounds_version')
    kind = bound_file.get('kind')
    result = {'policy': POLICY, 'grammar': VERSION, 'kind': kind,
              'snapshot_sha256': digest(files),
              'files': {p: f['sha256'] for p, f in files.items()},
              'mathematical_acceptance': False}
    if kind == 'research':
        keys(bound_file, {'version', 'kind'})
        if any(type(c) is not str for c in manifest['claims']):
            raise VerifierError('pir_research_string_claims_only')
        return {**result, 'admitted': True, 'score_eligible_after_review': False}
    if kind != 'construction':
        raise VerifierError('pir_submission_kind')
    keys(bound_file, {'version', 'kind', 'resources', 'constant_probe_bound'})
    entries, claims = bound_file['resources'], manifest['claims']
    if type(entries) is not list or len(entries) != 6 or len(claims) != 6:
        raise VerifierError('pir_six_joint_claims_required')
    resources = {}
    for name, entry, claim in zip(RESOURCES, entries, claims):
        keys(entry, {'resource', 'bound'})
        if entry['resource'] != name or type(claim) is not dict:
            raise VerifierError('pir_claim_order')
        if not {'bounds.json', 'proof.md'} <= set(claim['evidence']):
            raise VerifierError('pir_bound_evidence_required')
        pair = normalize(entry['bound'])
        if pair < ZERO:
            raise VerifierError('pir_vanishing_resource_envelope')
        if rational(claim['score']) != index(pair):
            raise VerifierError('pir_index_mismatch_' + name)
        if name == 'S' and pair > (1, 2):
            raise VerifierError('pir_storage_cap')
        if name in ('C', 'U', 'L') and pair[0] > rational({'numerator':'9','denominator':'10'}):
            raise VerifierError('pir_online_cap_' + name)
        if name == 'P' and pair[0] > 3:
            raise VerifierError('pir_preprocessing_cap')
        resources[name] = {'bound': entry['bound'], 'normal_form': [encoded(x) for x in pair],
                           'growth_index': encoded(index(pair))}
    constant = bound_file['constant_probe_bound']
    if constant is not None and (type(constant) is not int or not 1 <= constant <= 2**53-1
                                or normalize(entries[0]['bound']) > ZERO):
        raise VerifierError('pir_constant_probe_bound')
    return {**result, 'admitted': True, 'score_eligible_after_review': True,
            'resources': resources, 'constant_probe_bound': constant}


def admit(root):
    effective = load_config(root, 'verifier.json', 'submission')
    limits = effective['config']['limits']
    files = snapshot(Path(root) / 'submission', limits)
    return inspect_files(files, limits)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', default='.')
    parser.add_argument('--out', default='.yukon/admission.json')
    args = parser.parse_args()
    root, output = Path(args.root).resolve(), Path(args.out).resolve()
    if output.is_relative_to(root / 'submission') or output == root / 'verifier.json' or output == root / 'rules.md':
        parser.error('Admission output must be outside submission and protected inputs')
    clear_output(output)
    try:
        receipt = admit(root)
    except VerifierError as error:
        receipt = {'policy': POLICY, 'grammar': VERSION, 'admitted': False,
                   'mathematical_acceptance': False, 'reason': str(error)}
        write_json(output, receipt)
        print('PIR admission rejected: ' + str(error))
        return 2
    write_json(output, receipt)
    print('PIR format admission passed (' + receipt['kind'] + '); no mathematical review or score issued.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
