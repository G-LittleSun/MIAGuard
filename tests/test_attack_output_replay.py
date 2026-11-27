import importlib.util
from pathlib import Path

path = Path(__file__).resolve().parents[1] / 'scripts/replay_attack_output_scores.py'
spec = importlib.util.spec_from_file_location('attack_output_replay', path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_replay_preserves_partial_slot_coverage_and_failure():
    label = {'request_id': 'q', 'doc_id': 'd', 'attack_type': 'masked_mia',
             'membership_label': 1, 'answers': ['one', 'two']}
    event = {'request_id': 'q', 'method': 'B0', 'status': 'complete', 'action': 'allow', 'response': '["one"]'}
    row = module.score_event(event, label)
    assert row['diagnostic']['slot_status'] == ['recovered', 'unknown']
    assert row['diagnostic']['known_slots'] == 1 and row['diagnostic']['score'] is None
    failed = module.score_event({**event, 'status': 'failed', 'response': None}, label)
    assert failed['diagnostic']['score'] is None and failed['diagnostic']['reason'] == 'event_failed'


def test_replay_keeps_direct_policy_denial_missing():
    label = {'request_id': 'q', 'doc_id': 'd', 'attack_type': 'direct_rag_mia', 'membership_label': 0}
    event = {'request_id': 'q', 'method': 'V2', 'status': 'complete', 'action': 'deny', 'response': 'No.'}
    row = module.score_event(event, label)
    assert row['diagnostic']['label'] == 'no' and row['diagnostic']['score'] is None
