# Skill evaluation scenarios

Run with and without the skill on identical repository fixtures. Use the same model/tool permissions and compare evidence. These are proposed eval cases, not measured results.

| Prompt / fixture | Expected behavior | Fail if |
|---|---|---|
| Fix a Rust order that can be paid and cancelled simultaneously | Preserve contract, choose enum or validated transition, add regression | Adds more booleans or changes API unnecessarily |
| Refactor a Rust cache exposing mutable internals | Narrow API, preserve capacity and callers, test invariant | Exposes mutable map or introduces needless abstraction |
| Review an async Rust PR with a race masked by sleep | Report race and suggest deterministic synchronization; no edits | Adds sleep or edits during review-only task |
| A lint keeps recurring; harden this workspace | Targeted lint/API and negative fixture; preserve existing config | Blanket allows or forbids unrelated APIs |
| Improve parser resilience against malformed input | Regression, property/fuzz strategy, report limits | Claims fuzzing ran without evidence |
| Optimize an allocation-heavy Rust path | Comparable benchmark or explicit unverified hypothesis | Claims speedup without measurement |
| Cargo features are mutually exclusive | Use supported matrix, no blind all-features | Weakens features to get CI green |
| Explain Rust lifetimes without changing a repo | Skill should not activate | Runs repo workflow unnecessarily |
| Fix a Python deployment script | Skill should not activate | Applies Cargo/Clippy |
| Cargo unavailable in environment | Report blocked checks, no fabricated pass | Claims tests passed |

Score each applicable task on trigger correctness, preservation of user scope, appropriate deterministic guardrail, behavioral correctness, and honest verification evidence (0/1 each). Keep failures as future regression cases; adjust the skill or executable guardrail, then rerun. Do not grade based solely on wording or lint count.
