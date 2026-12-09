---
name: rust-guardrails
description: >-
  Improves Rust codebases with compiler-enforced invariants, narrow APIs,
  architecture boundaries, Clippy policies, and evidence-driven verification.
  Use when implementing, debugging, refactoring, reviewing, or hardening Rust
  code, Cargo workspaces, async or unsafe code, or recurring AI-generated defects.
  Do not use for Rust syntax explanations without repository work, unrelated
  languages, or deployment-only tasks.
---
# Rust guardrails

Make the correct implementation easy and the incorrect implementation difficult. Move recurring judgment from prose into types, APIs, executable checks, and tests. Preserve the repository's constraints and public contracts.

## 1. Inspect before changing

- Read applicable repository instructions, `Cargo.toml`, toolchain/MSRV, lint settings, CI, feature flags, and nearby code/tests. Identify the affected crate, callers, trust boundaries, and existing verification commands.
- Inspect the working tree without reverting user changes. For a bug, reproduce it or identify the missing evidence. Establish a baseline for performance claims.
- Choose the smallest change that meets the user's goal. Do not impose new architecture, dependencies, lint policies, or broad cleanup without a demonstrated need and appropriate authorization.
- For review-only tasks, report findings and suggested checks; do not edit unless requested.

## 2. Choose an enforceable guardrail

| If the problem is... | Prefer... |
|---|---|
| Invalid value or state | Private validated newtype, enum, or typestate |
| Misused API or repeated review feedback | Narrow API or targeted compiler/Clippy lint |
| Dependency or visibility violation | Private modules, crate boundaries, executable dependency check |
| Wrong behavior across many inputs | Regression test, property test, or fuzz target |
| Async race, unsafe invariant, or resource lifetime | Deterministic synchronization, Loom/Miri where applicable |
| Cross-component behavior | Integration or end-to-end verification |
| Performance claim | Comparable benchmark/profile before and after |
| Rule requiring contextual judgment | Focused instruction and human review |

Read [design patterns](references/design.md) for type, ownership, module or lint decisions. Read [verification](references/verification.md) for tests, async, unsafe, performance, or feature matrices. Read [architecture checks](references/architecture.md) for enforcing workspace dependency direction. Do not load unrelated references.

## 3. Implement and harden

- Validate untrusted inputs once at the boundary. Keep invariants intact through constructors, mutation, and deserialization. Use explicit fallible transitions for real external failures; do not encode speculative states.
- Prefer private fields and cohesive modules. Expose only necessary operations; avoid extra crates, traits, wrappers, cloning, allocation, or shared synchronization without a reason.
- Use `Result` for recoverable failures; preserve error context. Do not replace errors with silent defaults or indiscriminate panics. Keep cancellation and resource cleanup correct.
- Follow existing lint policy. Never add blanket `allow`, disable checks, weaken tests, or bypass ownership with unsafe code merely to pass verification. Justify any narrow exception.
- Fix the root cause. Remove superseded code within scope; search for other instances of the same defect. For recurring patterns, propose or add a targeted automated guardrail rather than accumulating prompt rules.
- Ban justification comments. Do not write comments to rationalize workarounds, retries, sleeps, or suppressions; strip stale or excuse comments in touched code and encode genuine invariants as types, `SAFETY:` contracts, tests, or lint rules.

## 4. Verify with evidence

1. Prefer the repository's documented CI or `xtask` commands and feature matrix. For an isolated bug, run the targeted regression first, then relevant broader checks.
2. If no equivalent workflow exists, use the bundled helper from the skill directory (`python3 scripts/verify.py --help`). Pass the actual project directory, and select `quick` or `full`. The helper runs formatting checks, compilation, Clippy, and (in full mode) tests; it does not fix files or install tools. It requires an existing lockfile by default. Use the explicit `--unlocked` option only when dependency resolution or lockfile changes are authorized. Use `--offline` if network access is not allowed. Do not assume all Cargo features are compatible.
3. Add tests for externally observable contracts, edge cases and regression conditions; avoid tests that only repeat the implementation. For compile-time contracts use compile-fail doctests or `trybuild` when justified.
4. For high-risk changes select additional checks from [verification](references/verification.md). A successful compiler run is not evidence of runtime correctness. Never claim faster execution without a measured, comparable baseline.
5. For state machines, async protocols, or multi-step CLI/service flows, include a concise user-perspective statechart (Mermaid) or update the repository's feature/contract map so reviewers can verify intent without reading every line of the diff.
6. Examine the final diff and rerun relevant checks after changes. Do not edit unrelated failures to make a run green. If checks are unavailable or fail, state exactly what was not verified and why.

## 5. Report and improve

Return:
- **Change / findings:** what changed (or prioritized review findings), with file locations.
- **Invariant / guardrail:** what now prevents recurrence, or why none was added.
- **Verification:** exact commands, pass/fail/not run, and relevant evidence (including statecharts, traces, or benchmarks when applicable).
- **Remaining risk:** unresolved failures, assumptions, incompatible configurations or follow-up work.

For repeated defects, prefer this order: eliminate invalid states -> narrow the API -> static or architectural check -> behavioral verification -> prose/review. Keep new checks fast, explain their remediation, and prove they detect the intended failure. Do not install tools, alter CI policies, update dependencies, or perform destructive operations without appropriate scope.

See [lint templates](assets/lints.toml) and [Clippy template](assets/clippy.toml) only when adding a justified lint policy; merge selectively, never overwrite existing configuration. See [eval scenarios](evals/scenarios.md) when evaluating this skill itself.
