# Verification selection

| Risk / behavior | Evidence to prefer |
|---|---|
| Bug | Failing regression before fix (when feasible), passing after |
| Domain invariant | Boundary cases and property tests (`proptest`) |
| Parser / untrusted bytes | Fuzzing (`cargo-fuzz`), panic/resource checks |
| Public output or protocol | Reviewed golden/snapshot (`insta`), round trips and compatibility fixtures |
| API/type contract | Compile-fail doctest or `trybuild` |
| Async / concurrent state | Controlled synchronization, cancellation, timeouts; Loom models if appropriate |
| Unsafe / FFI | Safety invariant review, targeted tests, Miri on supported paths |
| Bounded algorithmic safety | Kani with explicit bounds/assumptions; TLA+ for distributed models where justified |
| Integration | Real dependency or isolated test container, smoke/E2E behavior |
| Performance | Criterion/Divan or existing benchmarks, profiler, comparable conditions |
| Weak tests | Targeted mutation testing (`cargo-mutants`) |

Use existing tools first. These names are optional candidates, not mandatory dependencies. Check installed tool versions, platform, toolchain and CI constraints before using them. No bounded check, fuzz campaign, Miri run or test suite proves universal correctness.

## Feature maps and statecharts

- For CLIs, services, or multi-crate apps, maintain a compact feature/contract map (user-facing commands, endpoints, or public workflows mapped to entry points and expected observable invariants) so agents share exact vocabulary with maintainers instead of guessing.
- When changing `enum` state machines, typestates, async lifecycles, or TLA+/Kani models, output a concise Mermaid `stateDiagram-v2` written in domain/user terms (not raw internal fields) showing legal transitions and rejected edges, alongside any shortest counterexample trace from a failing check.

## Property tests

Assert the contract of the actual implementation, not the behavior of the standard library alone. For example, for a project-owned codec, generate valid values and check `decode(encode(value)) == value`; separately exercise malformed input, truncation and resource limits. For a cache, check capacity and the eviction policy. For financial logic, test conservation, overflow and rounding, not just happy paths. Keep counterexamples as regression tests.

## Runtime and async

Use an isolated local test environment; do not send test traffic to production. Verify response, state changes, error paths and cleanup. For races, use barriers/channels or controllable time rather than arbitrary sleeps. Test cancellation and failure propagation. Use tracing where useful, but avoid logging secrets or personal data. Do not assume spawned tasks complete merely because the initiating function returned.

## Feature matrix and CI

Run repository-defined supported feature sets, target triples, MSRV and default/no-default configurations as relevant. `--all-features` is suitable only when features are compatible. Use a fast feedback loop during implementation and broader checks before merge. Examples (adapt to actual package and policy):

```sh
cargo fmt --all -- --check
cargo check --workspace --locked --all-targets
cargo clippy --workspace --locked --all-targets -- -D warnings
cargo test --workspace --locked
```

An existing repository may intentionally allow warnings or require different target flags; do not change that policy without reason. Use `cargo deny check` only when the tool/config is present and the task calls for dependency policy. Schedule expensive fuzzing, mutation testing or Miri separately if appropriate. Do not auto-approve sensitive changes based solely on green checks.

## Performance

Measure the baseline and changed version on equivalent data, hardware, compiler/profile, feature flags and environment. Report sample variability, throughput or latency and allocations if relevant. Inspect a profile to confirm the bottleneck. Do not infer speedups from fewer clones or a smaller diff. If benchmarks cannot run, report the expected effect as a hypothesis.
