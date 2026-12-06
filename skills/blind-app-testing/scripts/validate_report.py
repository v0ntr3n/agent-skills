#!/usr/bin/env python3
"""Validate the mandatory test matrix; does not authenticate evidence or grade quality."""
import json
import sys
from itertools import product

STATUSES = {'PASS', 'FAIL', 'BLOCKED', 'NOT_TESTED'}


def ids(value, name):
    if not isinstance(value, list) or not value or not all(isinstance(x, str) and x.strip() for x in value) or len(set(value)) != len(value):
        raise ValueError(f'{name} must contain unique, nonempty strings')
    return value


def validate(report):
    required = set(product(ids(report['required_case_ids'], 'required_case_ids'), ids(report['required_run_ids'], 'required_run_ids')))
    results = report['results']
    if not isinstance(results, list):
        raise ValueError('results must be an array')
    observed = {}
    blockers = []
    for row in results:
        case, run = row['case_id'], row['run_id']
        if not all(isinstance(x, str) and x.strip() for x in (case, run)):
            raise ValueError('case_id and run_id must be nonempty strings')
        key = (case, run)
        if key in observed:
            raise ValueError(f'duplicate result: {key}')
        status, evidence, blocker = row['status'], row['evidence'], row['release_blocker']
        if status not in STATUSES or type(blocker) is not bool:
            raise ValueError(f'invalid status or blocker: {key}')
        if not isinstance(evidence, list) or not all(isinstance(x, str) and x.strip() for x in evidence):
            raise ValueError(f'invalid evidence list: {key}')
        if status in {'PASS', 'FAIL'} and not evidence:
            raise ValueError(f'evidence required: {key}')
        if blocker and status != 'FAIL':
            raise ValueError(f'confirmed blocker must be FAIL: {key}')
        if blocker:
            blockers.append(key)
        observed[key] = status
    failed = sorted(k for k in required if observed.get(k) == 'FAIL')
    incomplete = sorted(k for k in required if observed.get(k) not in {'PASS', 'FAIL'})
    gate = 'FAIL' if failed or blockers else 'INCONCLUSIVE' if incomplete else 'PASS'
    return {'mandatory_matrix_gate': gate, 'required_results': len(required), 'failed': failed, 'incomplete': incomplete, 'release_blockers': blockers, 'note': 'Other frozen release gates must be evaluated separately.'}


if __name__ == '__main__':
    try:
        if len(sys.argv) != 2:
            raise ValueError('usage: validate_report.py report.json')
        with open(sys.argv[1], encoding='utf-8') as f:
            result = validate(json.load(f))
        print(json.dumps(result, indent=2))
        sys.exit({'PASS': 0, 'FAIL': 1, 'INCONCLUSIVE': 2}[result['mandatory_matrix_gate']])
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'Invalid report: {exc}', file=sys.stderr)
        sys.exit(3)
