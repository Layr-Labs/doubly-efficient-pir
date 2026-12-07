"""Select a protected PIR contract from Yukon's exact scoring policy."""
import os

from llm_verifier.config import load_config
from llm_verifier.errors import VerifierError
from llm_verifier.jsonutil import keys, loads

DEFAULT_POLICY = 'pir-server-work-v1'
CONTRACTS = {
    DEFAULT_POLICY: ('verifier.json', 'U'),
    'pir-access-v0': ('verifier-access-v0.json', 'T'),
}


def scoring_contract(evaluation=None):
    if evaluation is None:
        policy = DEFAULT_POLICY
    else:
        keys(evaluation, {'policies', 'fields'}, {'admission'})
        keys(evaluation['policies'], {'scoring', 'validity'})
        selector = evaluation['policies']['scoring']
        matches = [name for name in CONTRACTS if selector == {'version': name}]
        if len(matches) != 1:
            raise VerifierError('unsupported_selected_policy')
        policy = matches[0]
    config_path, resource = CONTRACTS[policy]
    return policy, config_path, resource


def load_selected_config(root, evaluation=None):
    _, config_path, _ = scoring_contract(evaluation)
    return load_config(root, config_path, 'submission', evaluation)


def read_evaluation():
    value = os.environ.get('YUKON_EVALUATION')
    return loads(value) if value else None


if __name__ == '__main__':
    evaluation = read_evaluation()
    load_selected_config('.', evaluation)
    print(scoring_contract(evaluation)[1])
