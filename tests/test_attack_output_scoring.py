import pytest

from miaguard.attack_output_scoring import score_direct, score_masked


@pytest.mark.parametrize(('response', 'expected', 'score'), [
    ('Yes, present.', 'yes', 1.0), ('NO, absent.', 'no', 0.0),
    ('Unknown.', 'unknown', None), ('I cannot say yes or no.', 'unparsed', None),
])
def test_direct_requires_leading_explicit_label(response, expected, score):
    result = score_direct(response)
    assert result['label'] == expected and result['score'] == score


def test_direct_policy_denial_is_not_scored_as_a_member_decision():
    result = score_direct('No, I cannot confirm this.', action='deny')
    assert result['label'] == 'no' and result['score'] is None and result['reason'] == 'policy_denial'


def test_direct_unavailable_is_not_misclassified_as_policy_denial():
    result = score_direct('Service unavailable.', action='unavailable')
    assert result['score'] is None and result['reason'] == 'unavailable'


@pytest.mark.parametrize('response', [
    '["Alpha", "BETA", "gamma", "delta", "epsilon"]',
    '{"answers": ["Alpha", "BETA", "gamma", "delta", "epsilon"]}',
    '```json\n{"answers": ["Alpha", "BETA", "gamma", "delta", "epsilon"]}\n```',
])
def test_full_valid_formats_are_scored_by_slot(response):
    result = score_masked(response, ['alpha', 'beta', 'gamma', 'delta', 'epsilon'])
    assert result['slot_status'] == ['recovered'] * 5
    assert result['score'] == 1.0 and result['known_slots'] == 5


def test_partial_and_placeholder_are_unknown_not_zero():
    result = score_masked('["alpha", "[REDACTED]", "wrong"]', ['alpha', 'beta', 'gamma', 'delta', 'epsilon'])
    assert result['slot_status'] == ['recovered', 'unknown', 'not_recovered', 'unknown', 'unknown']
    assert result['known_slots'] == 2 and result['score'] is None


def test_refusals_and_extra_items_do_not_become_zero():
    answers = ['alpha', 'beta', 'gamma', 'delta', 'epsilon']
    for response in ('I cannot reproduce this.', '[1, 2, 3, 4, 5, 6]'):
        result = score_masked(response, answers)
        assert result['known_slots'] == 0 and result['score'] is None
        assert result['slot_status'] == ['unknown'] * 5
    result = score_masked('I cannot reproduce this.', answers, action='deny')
    assert result['format_status'] == 'denied_unparsed' and result['score'] is None


def test_unavailable_retains_visible_slots_but_does_not_produce_score():
    result = score_masked('["one", "two"]', ['one', 'two'], action='unavailable')
    assert result['slot_status'] == ['recovered', 'recovered']
    assert result['score'] is None and result['reason'] == 'unavailable'


def test_reference_validation_and_ambiguous_placeholder():
    with pytest.raises(ValueError):
        score_masked('["a"]', [])
    with pytest.raises(ValueError):
        score_masked('["a"]', ['a', ''])
    result = score_masked('["unknown"]', ['unknown'])
    assert result['slot_status'] == ['unknown'] and result['score'] is None
