"""Export only a trusted current-run llm-verifier dossier after PIR admission.

Hashes establish provenance, not reviewer identity. Never accept a dossier
uploaded by a participant; the workflow supplies organizer-produced artifacts.
"""
import argparse
import os
from pathlib import Path

from llm_verifier import pipeline
from llm_verifier.artifacts import verify_envelope, verify_intake
from llm_verifier.errors import VerifierError
from llm_verifier.files import clear_output, read_json, write_json
from llm_verifier.jsonutil import canonical, digest

from pir_admission import inspect_files, RESOURCES
from pir_policy import load_selected_config, scoring_contract

ROOT = Path(__file__).resolve().parent


def projection(record, root=ROOT):
    data = verify_envelope(record, 'dossier')
    if record['simulation']:
        raise VerifierError('simulation_cannot_publish_score')
    phases = data['phases']
    if len(phases) != 3:
        raise VerifierError('pir_proof_only_dossier_phases')
    verify_intake(phases[0], os.environ.get('LLMV_EXPECTED_INTAKE'))
    if canonical(pipeline.dossier(*phases, finalized_at_ns=data['finalized_at_ns'])) != canonical(record):
        raise VerifierError('pir_dossier_mismatch')
    intake = phases[0]
    effective = intake['data']['effective']
    policy, _, resource = scoring_contract(effective['evaluation'])
    trusted = load_selected_config(root, effective['evaluation'])
    for name in ('config', 'rules', 'policy_instructions', 'checker_files'):
        if canonical(effective[name]) != canonical(trusted[name]):
            raise VerifierError('pir_protected_contract_mismatch')
    files = intake['data']['files']
    admission = inspect_files(files, effective['config']['limits'], policy)
    result = dict(data['yukon_projection'])
    if result.get('scores') is not None:
        if not admission['score_eligible_after_review'] or not data['judgment']['valid']:
            raise VerifierError('pir_unreviewed_or_unscored')
        claims = intake['data']['manifest']['claims']
        exact = admission['resources'][resource]['growth_index']
        if len(data['score_records']) != 1 or data['score_records'][0]['record'] != exact:
            raise VerifierError('pir_reviewed_score_mismatch')
        result['metrics'] = {'pir': {
            'version': 'pir-bounds-v0', 'intake_sha256': intake['sha256'],
            'dossier_sha256': record['sha256'], 'admission': admission,
            'admission_sha256': digest(admission),
            'constant_probes_proved': admission['constant_probe_bound'] is not None,
            'resources': {r: {**admission['resources'][r],
                              'statement': claims[i]['statement'],
                              'evidence': {p: files[p]['sha256'] for p in claims[i]['evidence']}}
                          for i, r in enumerate(RESOURCES)}}}
    return result


def export(dossier_path, output, root=ROOT):
    if Path(dossier_path).resolve() == Path(output).resolve():
        raise VerifierError('distinct_output_paths_required')
    clear_output(output)
    write_json(output, projection(read_json(dossier_path), root))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dossier', required=True)
    parser.add_argument('--out', required=True)
    args = parser.parse_args()
    export(args.dossier, args.out)
