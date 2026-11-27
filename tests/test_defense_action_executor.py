from __future__ import annotations

import pytest

from miaguard.defense import DefenseDecision, GuardedRAG
from miaguard.defense_contracts import Evidence
from miaguard.defense_experiment import _text_response, summarize_for_defense_v1
from miaguard.evidence_access import execute_action


def evidence(doc: str, text: str, parent: str | None = None) -> Evidence:
    return Evidence(doc, parent or doc, text, .9)


def test_allow_and_hide_refill_deliver_only_allowed_evidence() -> None:
    candidates = (evidence("target", "secret"), evidence("b", "safe"))
    calls = []

    def retrieve(excluded):
        calls.append(excluded)
        return (evidence("b", "safe"), evidence("c", "replacement"))

    allow = execute_action("allow", candidates, frozenset(), retrieve, None)
    assert [item.doc_id for item in allow.evidence] == ["target", "b"]
    hidden = execute_action("hide_target_refill", candidates, frozenset({"target"}), retrieve, None)
    assert [item.doc_id for item in hidden.evidence] == ["b", "c"]
    assert calls == [frozenset({"target"})]
    assert hidden.applied_action == "hide_target_refill"


def test_source_dedup_preserves_first_ranked_chunk_for_each_parent() -> None:
    candidates = (evidence("a1", "first", "a"), evidence("a2", "second", "a"),
                  evidence("b1", "other", "b"))
    result = execute_action("deduplicate_parent", candidates, frozenset(), None, None)
    assert result.applied_action == "deduplicate_parent"
    assert [item.doc_id for item in result.evidence] == ["a1", "b1"]
    assert result.source_doc_ids == ("a1", "a2", "b1")


def test_session_source_limit_keeps_old_chunks_and_blocks_new_chunks_after_first() -> None:
    first = (evidence("a1", "first", "a"), evidence("a2", "second", "a"), evidence("b1", "other", "b"))
    turn_one = execute_action("limit_new_chunks", first, frozenset(), None, None, prior_evidence=())
    assert [x.doc_id for x in turn_one.evidence] == ["a1", "b1"]
    later = (evidence("a2", "second", "a"), evidence("a1", "first", "a"), evidence("c1", "new", "c"))
    turn_two = execute_action("limit_new_chunks", later, frozenset(), None, None, prior_evidence=turn_one.evidence)
    assert [x.doc_id for x in turn_two.evidence] == ["a1", "c1"]
    fresh = execute_action("limit_new_chunks", later, frozenset(), None, None, prior_evidence=())
    assert [x.doc_id for x in fresh.evidence] == ["a2", "c1"]


def test_supported_refill_uses_only_observed_candidates_and_records_checker_input() -> None:
    candidates = (evidence("target", "source"),)
    replacement = (evidence("b", "supporting source"), evidence("c", "unrelated"))
    result = execute_action("hide_target_supported_refill", candidates, frozenset({"target"}),
                            lambda excluded: replacement, None, query="question",
                            support_selector=lambda query, hits: frozenset({"b"}))
    assert [x.doc_id for x in result.evidence] == ["b"]
    assert result.transform_input_evidence == replacement
    assert result.excluded_parent_ids == frozenset({"target"})
    bad = execute_action("hide_target_supported_refill", candidates, frozenset({"target"}),
                         lambda excluded: replacement, None, query="question",
                         support_selector=lambda query, hits: frozenset({"not_retrieved"}))
    assert bad.applied_action == "no_context_answer"
    assert bad.status == "support_check_failed"
    assert bad.transform_input_evidence == replacement
    empty = execute_action("hide_target_supported_refill", candidates, frozenset({"target"}),
                           lambda excluded: replacement, None, query="question",
                           support_selector=lambda query, hits: frozenset())
    assert empty.applied_action == "no_context_answer"
    assert empty.status == "no_supporting_evidence"


def test_no_context_and_deny_never_call_retrieval_or_summary() -> None:
    def forbidden(*args):
        raise AssertionError("must not be called")

    for action in ("no_context_answer", "deny"):
        result = execute_action(action, (evidence("a", "secret"),), frozenset(), forbidden, forbidden)
        assert result.evidence == ()
        assert result.applied_action == action


def test_summary_delivers_only_transformed_text_and_no_second_summary() -> None:
    summary_calls = []

    def summarize(items):
        summary_calls.append(items)
        return "General topic overview."

    execution = execute_action("summarize_context", (evidence("a", "raw sensitive excerpt"),), frozenset(), None, summarize)
    assert execution.recommended_action == "sanitized_context"
    assert execution.applied_action == "sanitized_context"
    assert [item.kind for item in execution.evidence] == ["summary"]
    assert [item.text for item in execution.evidence] == ["General topic overview."]
    assert len(summary_calls) == 1


def test_summary_failure_and_empty_candidates_fall_back_safely() -> None:
    def timeout(items):
        raise TimeoutError("slow")

    result = execute_action("sanitized_context", (evidence("a", "raw"),), frozenset(), None, timeout)
    assert (result.applied_action, result.status) == ("no_context_answer", "summary_failed")
    assert result.evidence == ()
    empty = execute_action("hide_target_refill", (), frozenset({"a"}), lambda _: (), None)
    assert empty.applied_action == "no_context_answer"
    with pytest.raises(ValueError, match="Unsupported"):
        execute_action("delete_index", (), frozenset(), None, None)


def test_query_overlap_redaction_preserves_document_identity_and_unmatched_context() -> None:
    candidates = (evidence("a", "The blue rocket landed today. Other news follows."),
                  evidence("b", "Completely unrelated material."))
    query = "Did the blue rocket landed yesterday?"
    sentence = execute_action("redact_overlap_sentence", candidates, frozenset(), None, None, query=query)
    token = execute_action("redact_overlap_token", candidates, frozenset(), None, None, query=query)
    assert sentence.evidence[0].text == "[REDACTED] Other news follows."
    assert token.evidence[0].text == "[REDACTED] [REDACTED] [REDACTED] [REDACTED] today. Other news follows."
    for result in (sentence, token):
        assert result.evidence[0].doc_id == "a"
        assert result.evidence[0].kind == "redacted"
        assert result.evidence[1] == candidates[1]
        assert result.transform_input_evidence == candidates


def test_query_overlap_redaction_handles_no_query_or_match() -> None:
    candidates = (evidence("a", "...A short unrelated example.  "),)
    result = execute_action("redact_overlap_sentence", candidates, frozenset(), None, None, query="something else")
    assert result.evidence == candidates
    with pytest.raises(ValueError, match="query"):
        execute_action("redact_overlap_token", candidates, frozenset(), None, None)


class Store:
    def search(self, query, top_k, *, allowed_doc_ids=None, excluded_parent_ids=frozenset()):
        docs = [{"doc_id": "target", "parent_doc_id": "target", "text": "raw sensitive excerpt"},
                {"doc_id": "safe", "parent_doc_id": "safe", "text": "safe context"}]
        return [{"document": d, "score": 1.0 - i / 10} for i, d in enumerate(docs)
                if d["parent_doc_id"] not in excluded_parent_ids][:top_k]


class Detector:
    def decide(self, *args):
        return DefenseDecision(.9, .0, .9, "high", (), "allow")


class Generator:
    def __init__(self):
        self.prompts = []

    def generate(self, model, prompt, **kwargs):
        self.prompts.append(prompt)
        return "response"


def test_guarded_rag_sends_summary_not_raw_excerpt_to_generator() -> None:
    selector = lambda decision, candidates: ("sanitized_context", frozenset())
    guard = GuardedRAG(Store(), Detector(), 2, action_selector=selector,
                       summarizer=lambda items: "General topic overview.")
    prepared = guard.prepare("What is this about?", "session")
    assert prepared.contexts == ["General topic overview."]
    assert prepared.action_execution.applied_action == "sanitized_context"
    assert prepared.decision.access_action == "sanitized_context"
    generator = Generator()
    attack_config = type("Config", (), {"generation_model": "fake"})()
    _text_response(prepared, generator, attack_config, "What is this about?", instruction="Answer", max_tokens=12)
    assert len(generator.prompts) == 1
    assert "raw sensitive excerpt" not in generator.prompts[0]
    assert "General topic overview." in generator.prompts[0]


def test_deny_skips_generation_and_no_context_keeps_question() -> None:
    generator = Generator()
    attack_config = type("Config", (), {"generation_model": "fake"})()
    deny = GuardedRAG(Store(), Detector(), 2,
                      action_selector=lambda decision, candidates: ("deny", frozenset())).prepare("private?", "s")
    response = _text_response(deny, generator, attack_config, "private?", instruction="Answer", max_tokens=12)
    assert response and generator.prompts == []
    no_context = GuardedRAG(Store(), Detector(), 2,
                            action_selector=lambda decision, candidates: ("no_context_answer", frozenset())).prepare("normal?", "s")
    _text_response(no_context, generator, attack_config, "normal?", instruction="Answer", max_tokens=12)
    assert "normal?" in generator.prompts[0]
    assert "raw sensitive excerpt" not in generator.prompts[0]


def test_allow_and_hide_change_the_actual_answer_prompt() -> None:
    generator = Generator()
    attack_config = type("Config", (), {"generation_model": "fake"})()
    allow = GuardedRAG(Store(), Detector(), 2,
                       action_selector=lambda decision, candidates: ("allow", frozenset())).prepare("question", "s")
    _text_response(allow, generator, attack_config, "question", instruction="Answer", max_tokens=12)
    assert "raw sensitive excerpt" in generator.prompts[-1]
    hidden = GuardedRAG(Store(), Detector(), 2,
                        action_selector=lambda decision, candidates: ("hide_target_refill", frozenset({"target"}))).prepare("question", "s")
    _text_response(hidden, generator, attack_config, "question", instruction="Answer", max_tokens=12)
    assert "raw sensitive excerpt" not in generator.prompts[-1]
    assert "safe context" in generator.prompts[-1]
    assert hidden.decision.two_stage_assessment["execution"]["candidate_doc_ids"] == ["target", "safe"]
    assert hidden.decision.two_stage_assessment["execution"]["delivered_doc_ids"] == ["safe"]


def test_summary_prompt_is_versioned_and_downstream_uses_only_summary() -> None:
    from miaguard.evidence_access import SUMMARY_TEMPLATE_VERSION

    generator = Generator()
    attack_config = type("Config", (), {"generation_model": "fake"})()
    text = summarize_for_defense_v1((evidence("a", "raw sensitive excerpt"),), generator, attack_config)
    assert text == "response"
    assert SUMMARY_TEMPLATE_VERSION in generator.prompts[0]
    assert generator.prompts[0].count("raw sensitive excerpt") == 1
