# Evaluation Protocol

Adapt weights, anchors, and release thresholds to the target domain **before** freezing the protocol.

## Default Rubric

| Category | Weight |
| --- | ---: |
| Functional correctness | 30 |
| Data integrity and persistence | 20 |
| Usability and discoverability | 15 |
| Error handling and resilience | 15 |
| Security and privacy | 10 |
| Performance | 5 |
| Accessibility | 5 |

### Rating Anchors (0–4)

| Rating | Meaning |
| ---: | --- |
| `0` | Unusable — core journey cannot be completed |
| `1` | Major failures — frequent breakage or data loss |
| `2` | Partially meets acceptance criteria — notable gaps or workarounds required |
| `3` | Meets acceptance criteria with minor issues |
| `4` | Meets all tested criteria with verified evidence |

Define category-specific observable anchors in the frozen rubric before execution.

- Mark categories with insufficient evidence as `unknown` — never `0` or `4`.
- Compute weighted score as `weight × rating / 4` only when every required category has sufficient evidence.
- Exclude non-applicable categories only by predeclared policy, and normalize remaining weights to 100 before testing.

### Example Release Policy

Adapt before freezing:

- Aggregate score `>= 85 / 100`
- All mandatory cases `PASS` in every required replicate
- Zero confirmed `Critical` or `High` release-blocking defects
- 100% mandatory coverage verified

Decision rules:

- Any confirmed release blocker yields `FAIL`.
- Missing mandatory evidence (with no confirmed blocker) yields `INCONCLUSIVE`.
- A passing score is not a security certification.

## Case Design

For each test case, record:

- `case_id` and `required` flag (`true` / `false`)
- User goal (outcome-focused, never a UI click script)
- Initial fixture and environment preconditions
- Expected observable outcome
- Hidden deterministic assertions (withheld from exploratory testers)
- Scope boundaries

Include positive, negative, boundary, and recovery cases.

**Example goal:** "Record a $45.00 meal expense and verify that the monthly total updates accurately."
**Independent check:** Reload or reauthenticate and assert both the persisted record and the recalculated monthly total via an authorized view or API.

## Replication and Comparison

- Use clean, independent contexts and reset fixtures between every run.
- Record actual model/tool versions, browser, viewport, runtime, build IDs, and environmental differences in the private orchestrator log.
- Use three isolated replicates as an initial pilot; report median, range, failure count, and denominators. Do not claim statistical significance from three runs.
- Predefine the meaningful improvement threshold and tie-break rule before running comparisons. Use paired tasks and balanced or randomized execution order.
- Preserve raw artifacts and transcripts privately so leakage audits can be reproduced.
- A true ablation changes only the single factor under test.

## Severity Classification

| Severity | Definition |
| --- | --- |
| **Critical** | Verified catastrophic data loss, cross-account data exposure, or other severe harm |
| **High** | Core workflow blocked, serious integrity or authorization failure, or major regression without a reasonable workaround |
| **Medium** | Significant degradation with a viable workaround |
| **Low** | Minor usability, layout, or cosmetic defect |

Classify severity strictly from observed impact, never speculative risk. Report suspected but unverified vulnerabilities as **unconfirmed**. Define which severities act as release blockers before the evaluation begins.
