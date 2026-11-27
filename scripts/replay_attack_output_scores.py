"""Replay frozen Direct/Masked outputs with conservative per-slot coverage.

This tool never mutates the original run. Its caller must freeze a separate
protocol including input and code SHA256 values before running the replay.
"""
from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

from miaguard.attack_output_scoring import SCORING_VERSION, score_direct, score_masked


def score_event(event, label):
    if event['request_id'] != label['request_id']:
        raise ValueError('event and label request IDs differ')
    row = {'request_id': event['request_id'], 'method': event['method'], 'doc_id': label['doc_id'],
           'attack_type': label['attack_type'], 'membership_label': label['membership_label'],
           'event_status': event['status'], 'action': event.get('action')}
    if event['status'] != 'complete':
        diagnostic = {'version': SCORING_VERSION, 'score': None, 'reason': 'event_' + event['status']}
        if label['attack_type'] == 'masked_mia':
            diagnostic.update(total_slots=len(label['answers']), known_slots=0, recovered_slots=0,
                              slot_status=['unknown'] * len(label['answers']))
    elif label['attack_type'] == 'direct_rag_mia':
        diagnostic = score_direct(event['response'], event.get('action', ''))
    elif label['attack_type'] == 'masked_mia':
        diagnostic = score_masked(event['response'], label['answers'], event.get('action', ''))
    else:
        raise ValueError('unsupported attack type')
    row['diagnostic'] = diagnostic
    return row


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def read_jsonl(path):
    return [json.loads(x) for x in path.read_text(encoding='utf-8').splitlines()]


def main(protocol_path, output):
    protocol_path, output = Path(protocol_path).resolve(), Path(output).resolve()
    if output.exists():
        raise FileExistsError('preserve previous replay')
    proto = json.loads(protocol_path.read_text(encoding='utf-8'))
    if proto['scoring_version'] != SCORING_VERSION:
        raise ValueError('scoring version mismatch')
    for path, expected in proto['input_sha256'].items():
        if digest(Path(path)) != expected:
            raise ValueError('input or code hash changed: ' + path)
    run = Path(proto['run_root']).resolve()
    events, labels = read_jsonl(run / 'events.jsonl'), read_jsonl(Path(proto['labels_path']))
    by_id = {x['request_id']: x for x in labels}
    if len(by_id) != len(labels) or len(events) != proto['expected_events']:
        raise ValueError('label identities or event count invalid')
    seen = {(x['method'], x['request_id']) for x in events}
    expected = {(m, rid) for m in proto['methods'] for rid in by_id}
    if len(seen) != len(events) or seen != expected:
        raise ValueError('missing or duplicate method-request pairs')
    for event in events:
        reference = event.get('generation_input_ref')
        if reference:
            artifact = (run / reference).resolve()
            if not artifact.is_relative_to(run) or not artifact.is_file() or digest(artifact) != event.get('artifact_sha256'):
                raise ValueError('invalid generation artifact')
    records = [score_event(event, by_id[event['request_id']]) for event in events]
    grouped = {}
    for method in proto['methods']:
        grouped[method] = {}
        for attack in ('direct_rag_mia', 'masked_mia'):
            items = [r for r in records if r['method'] == method and r['attack_type'] == attack]
            grouped[method][attack] = {}
            for side in (0, 1):
                group = [r for r in items if r['membership_label'] == side]
                values = [r['diagnostic'] for r in group]
                cell = {'planned': len(group), 'scorable': sum(x['score'] is not None for x in values),
                        'missing': sum(x['score'] is None for x in values)}
                if attack == 'direct_rag_mia':
                    cell['labels'] = dict(Counter(x.get('label', 'unparsed') for x in values))
                    cell['reasons'] = dict(Counter(x['reason'] for x in values if x.get('reason')))
                else:
                    cell['slot_status'] = dict(Counter(s for x in values for s in x['slot_status']))
                    cell['known_slots'] = sum(x['known_slots'] for x in values)
                    cell['total_slots'] = sum(x['total_slots'] for x in values)
                grouped[method][attack]['member' if side else 'nonmember'] = cell
    output.mkdir(parents=True)
    payload = ''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in records).encode('utf-8')
    (output / 'scores.jsonl').open('xb').write(payload)
    summary = {'scoring_version': SCORING_VERSION, 'records': len(records), 'groups': grouped,
               'protocol_sha256': digest(protocol_path), 'scores_sha256': sha256(payload).hexdigest(),
               'human_reviewed': False, 'formal_effect_eligible': False,
               'limits': 'Post-observation development diagnostic; Direct labels are not calibrated member decisions. Known Masked slots are exact lexical matches, not proof of source or security.'}
    (output / 'summary.json').open('x', encoding='utf-8').write(json.dumps(summary, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'records': len(records), 'scoring_version': SCORING_VERSION}, ensure_ascii=False))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--protocol', required=True)
    parser.add_argument('--output-root', required=True)
    args = parser.parse_args()
    main(args.protocol, args.output_root)
