---
name: blind-app-testing
description: >-
  Independently evaluate a running application through isolated black-box testing,
  hidden holdout cases, deterministic assertions, and blinded scoring. Use whenever
  the user asks to test release readiness, run a black-box QA or UX audit, verify
  regressions on a staging or local build, validate persistent end-to-end user
  journeys, or run an unbiased A/B comparison between application builds — even if
  they do not explicitly mention "blind testing".
license: MIT
---

# Blind Application Testing

Evaluate actual user outcomes through reproducible, independently verified evidence. Do not accept implementation claims as proof of correctness, and never modify the application under test during an evaluation round.

## Bundled Resources

Load bundled resources only when needed for the current step:

- [`references/protocol.md`](references/protocol.md) — Read during **Step 1** and **Step 4** for the default weighted rubric, 0–4 rating anchors, case design rules, replication guidelines, and severity definitions.
- [`references/report-template.md`](references/report-template.md) — Read during **Step 4** for the required Markdown report layout and the JSON schema accepted by the report validator.
- [`scripts/validate_report.py`](scripts/validate_report.py) — Execute during **Step 4** to verify mandatory case/run matrix coverage and release-blocker gates on structured JSON results.

## Workflow

### 1. Establish Scope and Freeze the Protocol

Before interacting with the application, collect and record:

- **Target & authorization:** Authorized application URL or executable, test credentials, and environment boundaries. Prefer staging environments and synthetic data. Never run destructive, load, or security probes against production without explicit authorization.
- **Frozen protocol:** Build identifier, environment details, initial fixtures, representative user journeys, expected observable outcomes, severity rules, scoring rubric, coverage targets, execution budgets, and release gates.

Read [`references/protocol.md`](references/protocol.md), adapt the rubric weights and release thresholds to the domain, and freeze an immutable copy with a timestamp or digest before testing starts. Freezing criteria beforehand prevents post-hoc rationalization when unexpected defects appear. Record any later adjustments as a new evaluation round rather than retroactive edits.

Prepare hidden holdout cases directly from user requirements and product goals — never from implementation internals. Keep hidden assertions and expected values unavailable to both the builder and exploratory testers (the automated execution harness may read assertions, while the blind tester must not).

### 2. Isolate Roles and Contexts

Separate responsibilities so no participant grades their own assumptions:

| Role | Responsibility | Access Boundary |
| --- | --- | --- |
| **Orchestrator** | Freezes protocol, assigns anonymous build IDs, enforces isolation, holds private mapping | Full protocol control; reveals identity mapping only after grading locks |
| **Builder** | Implements the application | No access to hidden holdout cases or frozen evaluation artifacts |
| **Test Designer** | Authors independent user goals, fixtures, and hidden assertions | Works from requirements, not builder internals |
| **Blind Tester** | Operates the running app from user goals and authorized credentials | Fresh context and browser profile; no source code, builder chat, or hidden answers |
| **Judge** | Grades anonymized evidence against the frozen rubric | No builder history, commit metadata, or favored-build cues |

Enforce isolation outside prompts whenever the runtime supports separate subagents, browser profiles, or sandboxes. If the runtime cannot isolate roles or contexts, state the limitation explicitly in the report and label the output a **non-blind review** — never claim isolation that did not happen.

For multi-build comparisons, randomize build labels and execution order while holding fixtures, hardware, tool versions, budgets, and task prompts constant. Record any residual identity cues that cannot be stripped. A single-build evaluation is a valid independent black-box audit, not an ablation experiment.

### 3. Execute Against the Running Application

Give testers **user goals**, not step-by-step UI click paths, so discoverability and workflow friction surface naturally.

1. Start with realistic first-use journeys, then run exploratory, boundary, and recovery checks covering applicable areas: core functionality, persistence, input validation, duplicate submissions, interruptions, concurrency, responsive layouts, accessibility, authorization, and performance.
2. Stay strictly within authorized accounts and targets; avoid destructive actions or uncontrolled external side effects.
3. **Verify durable outcomes independently.** A toast notification or immediate UI render does not prove persistence. Reload the page, reauthenticate, read back state through an authorized API/view, or run an independent harness assertion. Use deterministic assertions for objective facts and reserve qualitative scoring for criteria such as discoverability.
4. **Record every case completely:** Case ID, Run ID, initial state, inputs, reproduction steps, expected vs. actual outcome, redacted evidence paths, status, severity, and impact. Redact credentials and personal data from all logs and screenshots.
5. **Never fabricate or default to `PASS`:**
   - Unexecuted case -> `NOT_TESTED`
   - Inaccessible environment or unverified outcome -> `BLOCKED`
6. **Replicate runs:** Execute at least three isolated replicates per build as an initial baseline where feasible, resetting fixtures between runs. Increase repetitions when variance or release risk is high (three runs do not establish statistical significance). Preserve failed runs and timeouts; report failure counts, medians, and ranges.

### 4. Audit Leakage, Grade, and Validate

1. **Strip identity cues:** Before scoring, remove build identifiers, branch names, commit hashes, author names, and implementation notes from judge-facing artifacts without altering observable behavior.
2. **Score against the frozen rubric:** Present randomized artifacts to independent judges using deterministic assertions and the calibrated 0–4 anchors in [`references/protocol.md`](references/protocol.md). Resolve judge disagreements through the predefined adjudication rule.
3. **Apply release gates strictly:** Never adjust thresholds after seeing results. Evaluate release gates independently of the aggregate score:
   - Any confirmed release blocker -> `FAIL`
   - Missing mandatory coverage or credible evidence (with no confirmed blocker) -> `INCONCLUSIVE`
   - All frozen gates satisfied with verified evidence -> `PASS`
4. **Validate structured results:** Format the final report using [`references/report-template.md`](references/report-template.md). When structured JSON results are produced, run:

```sh
python3 scripts/validate_report.py report.json
```

(Run relative to this skill directory.) Check the exit code (`0` = `PASS`, `1` = `FAIL`, `2` = `INCONCLUSIVE`, `3` = invalid schema). Remember that the script validates matrix completeness and blocker consistency only — it does not authenticate evidence or evaluate qualitative gates.

### 5. Post-Evaluation Remediation and Regression

Only after evaluation and verdicts are locked:

1. Reproduce confirmed defects against the codebase.
2. Write failing automated regression tests that capture each root cause.
3. Fix the defects, verify the regression tests pass, and add them to CI.
4. Re-run the frozen evaluation suite **plus** fresh hidden holdout cases to detect overfitting to known tests. Document any fixture or coverage changes.

## Deliverables

Return a complete evaluation package following [`references/report-template.md`](references/report-template.md):

- Evidence-backed release verdict (`PASS`, `FAIL`, or `INCONCLUSIVE`)
- Anonymized run results and coverage matrix (with explicit `NOT_TESTED` / `BLOCKED` entries)
- Category scores (or explicit `unknown` where evidence is insufficient), medians, and ranges
- Reproducible defect reports with severity, frequency, and redacted evidence locations
- Disclosed isolation and coverage limitations
- Prioritized post-evaluation remediation plan (and build identity disclosure only after comparative grading is locked)
