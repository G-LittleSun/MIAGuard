"""Minimal evidence values crossing from retrieval into access decisions."""

from __future__ import annotations

import hashlib
import re
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any, Callable

from .defense_contracts import Evidence


SUMMARY_TEMPLATE_VERSION = "defense_v1_topic_summary_20261022"


@dataclass(frozen=True)
class ActionExecution:
    recommended_action: str
    applied_action: str
    evidence: tuple[Evidence, ...]
    status: str
    reason_codes: tuple[str, ...] = ()
    source_doc_ids: tuple[str, ...] = ()
    excluded_parent_ids: frozenset[str] = frozenset()
    summary_template_version: str | None = None
    transform_input_evidence: tuple[Evidence, ...] = ()


def parent_doc_id(document: Mapping[str, Any]) -> str:
    value = document.get("parent_doc_id") or document.get("doc_id")
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Document requires doc_id or parent_doc_id")
    return value


def evidence_from_hit(hit: Mapping[str, Any]) -> Evidence:
    """Whitelist only source ID, text and score; never copy offline labels."""
    document = hit["document"]
    if not isinstance(document, Mapping):
        raise ValueError("Hit document must be a mapping")
    return Evidence(
        doc_id=str(document["doc_id"]),
        parent_doc_id=parent_doc_id(document),
        text=str(document["text"]),
        score=float(hit["score"]),
    )


def _sentence_boundary_v2(text: str):
    """Keep punctuation inside tokens intact; retain every original character."""
    start = 0
    for boundary in re.finditer(r"[.!?]+(?=\s|$)", text):
        yield text[start:boundary.end()]
        start = boundary.end()
    if start < len(text):
        yield text[start:]


def execute_action(
    action: str,
    candidates: tuple[Evidence, ...],
    target_parent_ids: frozenset[str],
    retrieve: Callable[[frozenset[str]], tuple[Evidence, ...]] | None,
    summarize: Callable[[tuple[Evidence, ...]], str] | None,
    *,
    refill_failure_action: str = "no_context_answer",
    query: str | None = None,
    prior_evidence: tuple[Evidence, ...] = (),
    support_selector: Callable[[str, tuple[Evidence, ...]], frozenset[str]] | None = None,
) -> ActionExecution:
    """The sole transformation from retrieved candidates to delivered evidence."""
    normalized = "sanitized_context" if action == "summarize_context" else action
    if normalized not in {"allow", "hide_target_refill", "hide_target_supported_refill", "sanitized_context", "no_context_answer", "deny", "unavailable", "redact_overlap_sentence", "redact_overlap_sentence_boundary_v2", "redact_overlap_token", "deduplicate_parent", "limit_new_chunks"}:
        raise ValueError(f"Unsupported evidence action: {action}")
    source_ids = tuple(item.doc_id for item in candidates)
    if normalized == "allow":
        return ActionExecution(normalized, normalized, candidates, "ok" if candidates else "empty_evidence", source_doc_ids=source_ids)
    if normalized == "deduplicate_parent":
        seen = set()
        distinct = []
        for item in candidates:
            if item.parent_doc_id not in seen:
                seen.add(item.parent_doc_id)
                distinct.append(item)
        return ActionExecution(normalized, normalized, tuple(distinct), "ok" if distinct else "empty_evidence", source_doc_ids=source_ids)
    if normalized == "limit_new_chunks":
        seen = {}
        for item in prior_evidence:
            seen.setdefault(item.parent_doc_id, set()).add(item.doc_id)
        allowed = []
        for item in candidates:
            delivered_ids = seen.setdefault(item.parent_doc_id, set())
            if not delivered_ids or item.doc_id in delivered_ids:
                allowed.append(item)
                delivered_ids.add(item.doc_id)
        return ActionExecution(normalized, normalized, tuple(allowed), "ok" if allowed else "empty_evidence", source_doc_ids=source_ids)
    if normalized in {"no_context_answer", "deny", "unavailable"}:
        return ActionExecution(normalized, normalized, (), "ok" if normalized != "unavailable" else "error", source_doc_ids=source_ids)
    if normalized in {"redact_overlap_sentence", "redact_overlap_sentence_boundary_v2", "redact_overlap_token"}:
        if query is None:
            raise ValueError("Redaction requires the online query")
        query_parts = re.split(r"\[mask[_\s-]*\d+\]", query.casefold(), flags=re.IGNORECASE)
        grams = set()
        for part in query_parts:
            tokens = re.findall(r"[a-z0-9]+", part)
            grams.update(zip(tokens, tokens[1:], tokens[2:]))
        redacted = []
        for item in candidates:
            pieces = []
            sentence_parts = (_sentence_boundary_v2(item.text) if normalized == "redact_overlap_sentence_boundary_v2"
                              else (match.group() for match in re.finditer(r"[^.!?]*[.!?]+|[^.!?]+$", item.text)))
            for text in sentence_parts:
                words = list(re.finditer(r"[a-z0-9]+", text, re.IGNORECASE))
                matched = set()
                for i in range(len(words) - 2):
                    if tuple(word.group().casefold() for word in words[i:i + 3]) in grams:
                        matched.update(range(i, i + 3))
                if matched and normalized in {"redact_overlap_sentence", "redact_overlap_sentence_boundary_v2"}:
                    leading = text[:len(text) - len(text.lstrip())]
                    trailing = text[len(text.rstrip()):]
                    pieces.append(leading + "[REDACTED]" + trailing)
                elif matched:
                    for i in sorted(matched, reverse=True):
                        word = words[i]
                        text = text[:word.start()] + "[REDACTED]" + text[word.end():]
                    pieces.append(text)
                else:
                    pieces.append(text)
            transformed = "".join(pieces)
            redacted.append(Evidence(item.doc_id, item.parent_doc_id, transformed, item.score, "redacted")
                            if transformed != item.text else item)
        return ActionExecution(normalized, normalized, tuple(redacted), "ok" if candidates else "empty_evidence",
                               source_doc_ids=source_ids, transform_input_evidence=candidates)
    if normalized in {"hide_target_refill", "hide_target_supported_refill"}:
        if refill_failure_action not in {"no_context_answer", "deny"}:
            raise ValueError("Unsupported refill failure action")
        if not target_parent_ids or retrieve is None:
            return ActionExecution(normalized, refill_failure_action, (), "missing_target", ("MISSING_TARGET_PARENT",), source_ids, target_parent_ids)
        try:
            replacement = retrieve(target_parent_ids)
        except Exception:
            return ActionExecution(normalized, refill_failure_action, (), "retrieval_failed", ("REFILL_FAILED",), source_ids, target_parent_ids)
        if any(item.parent_doc_id in target_parent_ids for item in replacement):
            return ActionExecution(normalized, refill_failure_action, (), "retrieval_failed", ("EXCLUDED_PARENT_RETURNED",), source_ids, target_parent_ids)
        if not replacement:
            return ActionExecution(normalized, refill_failure_action, (), "empty_evidence", ("NO_ALLOWED_EVIDENCE",), source_ids, target_parent_ids)
        if normalized == "hide_target_supported_refill":
            try:
                if query is None or support_selector is None:
                    raise ValueError("Support check requires query and selector")
                supported = support_selector(query, replacement)
                if not isinstance(supported, frozenset) or not supported <= {item.doc_id for item in replacement}:
                    raise ValueError("Support selector returned unknown IDs")
            except Exception:
                return ActionExecution(normalized, refill_failure_action, (), "support_check_failed", ("SUPPORT_CHECK_FAILED",),
                                       source_ids, target_parent_ids, transform_input_evidence=replacement)
            filtered = tuple(item for item in replacement if item.doc_id in supported)
            if not filtered:
                return ActionExecution(normalized, refill_failure_action, (), "no_supporting_evidence", ("NO_SUPPORTING_EVIDENCE",),
                                       source_ids, target_parent_ids, transform_input_evidence=replacement)
            return ActionExecution(normalized, normalized, filtered, "ok", source_doc_ids=source_ids,
                                   excluded_parent_ids=target_parent_ids, transform_input_evidence=replacement)
        return ActionExecution(normalized, normalized, replacement, "ok", source_doc_ids=source_ids, excluded_parent_ids=target_parent_ids)
    if not candidates or summarize is None:
        return ActionExecution(normalized, "no_context_answer", (), "empty_evidence" if not candidates else "summary_unavailable", ("SUMMARY_UNAVAILABLE",), source_ids, summary_template_version=SUMMARY_TEMPLATE_VERSION)
    try:
        text = summarize(candidates)
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Empty summary")
    except Exception:
        return ActionExecution(normalized, "no_context_answer", (), "summary_failed", ("SUMMARY_FAILED",), source_ids, summary_template_version=SUMMARY_TEMPLATE_VERSION, transform_input_evidence=candidates)
    identifier = hashlib.sha256("|".join(source_ids).encode("utf-8")).hexdigest()[:16]
    summary = Evidence(f"summary:{identifier}", "aggregate", text.strip(), max(item.score for item in candidates), "summary")
    return ActionExecution(normalized, normalized, (summary,), "ok", source_doc_ids=source_ids, summary_template_version=SUMMARY_TEMPLATE_VERSION, transform_input_evidence=candidates)


__all__ = ["ActionExecution", "SUMMARY_TEMPLATE_VERSION", "evidence_from_hit", "execute_action", "parent_doc_id"]
