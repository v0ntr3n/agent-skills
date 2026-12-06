# Independent Application Evaluation Report

- **Evaluation ID / protocol digest:**
- **Scope and authorized environment:**
- **Anonymous build ID:**
- **Required runs / actual runs:**
- **Verdict:** `PASS` / `FAIL` / `INCONCLUSIVE`
- **Overall score:** `<score>/100` or `unknown`
- **Isolation and coverage limitations:**

## Coverage and Run Results

| Case ID | Run ID | Required | Status | Evidence | Severity | Release Blocker |
| --- | --- | --- | --- | --- | --- | --- |

## Scorecard

| Category | Frozen Weight | Rating or `unknown` | Evidence and Rationale |
| --- | ---: | --- | --- |

Report median and range across comparable replicates; flag any incomplete, timed-out, or invalid runs.

## Defects

For each confirmed defect, include:

- **Defect ID & Severity:**
- **Impact & Frequency:** (e.g., `3/3 runs`)
- **Initial Fixture:**
- **Reproduction Steps:**
- **Expected vs. Actual Outcome:**
- **Redacted Evidence Location:**
- **Suggested Regression Assertion:**

## Release Gates

List every frozen gate, its supporting evidence, and its outcome (`PASS`, `FAIL`, or `INCONCLUSIVE`). Explicitly list all unknowns, unauthorized areas, and untested scope.

## Remediation

Prioritize verified defects for post-evaluation fixes. Do not modify the evaluated build during grading. Specify required regression tests and fresh holdout cases for the next evaluation round.

## Structured Report Format (Optional Validator)

`scripts/validate_report.py` accepts a JSON object with:

- `required_case_ids`: nonempty array of unique strings
- `required_run_ids`: nonempty array of unique strings
- `results`: array of result objects, each containing:
  - `case_id` (nonempty string)
  - `run_id` (nonempty string)
  - `status` (`"PASS"`, `"FAIL"`, `"BLOCKED"`, or `"NOT_TESTED"`)
  - `evidence` (array of nonempty strings; required when `status` is `"PASS"` or `"FAIL"`)
  - `release_blocker` (boolean; may be `true` only when `status` is `"FAIL"`)

Example `report.json`:

```json
{
  "required_case_ids": ["case-login", "case-create-expense"],
  "required_run_ids": ["run-1", "run-2", "run-3"],
  "results": [
    {
      "case_id": "case-login",
      "run_id": "run-1",
      "status": "PASS",
      "evidence": ["artifacts/run-1/login-session.json"],
      "release_blocker": false
    }
  ]
}
```

The validator checks mandatory case/run matrix completeness and confirmed release blockers only; evaluate all other frozen release gates separately.
