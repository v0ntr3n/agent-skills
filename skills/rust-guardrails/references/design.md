# Rust design and static guardrails

## Domain types

Use a newtype when values share a primitive representation but not meaning. Enforce validation in a private constructor and at every deserialization or mutation path. Example:

```rust
use std::num::NonZeroU64;

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub struct Amount(NonZeroU64);

impl Amount {
    pub fn new(value: u64) -> Option<Self> {
        NonZeroU64::new(value).map(Self)
    }
    pub fn get(self) -> u64 { self.0.get() }
}
```

Choose an error type with context when callers must distinguish failures. `NonZeroU64` does not enforce currency, account limits, or overflow rules. Test all additional domain constraints. Deriving deserialization for a wrapper around an unconstrained primitive can bypass validation; use a checked conversion or custom deserializer.

Use enums for exclusive states; typestate when transitions must be restricted at compile time and states are statically known. Persisted/runtime states often fit enums better. Do not mistake a type transition for a successful external side effect.

```rust
pub enum OrderStatus {
    Pending,
    Paid,
    Shipped { tracking_id: String },
    Cancelled,
}
```

Private state and validated transition methods can additionally enforce legal state transitions. Use compile-fail tests for intentionally rejected calls.

## Ownership, errors, deep modules

- Prefer borrowed data when ownership is unnecessary; move owned data when natural. Clone deliberately. Do not contort lifetimes to avoid a cheap copy, or introduce `Arc<Mutex<_>>` just to silence the borrow checker.
- Keep locks short; avoid holding synchronous lock guards across `.await`. Check cancellation, task ownership, bounded queues and timeout behavior in async code.
- Expose behavior rather than raw mutable internals. Default to private, then `pub(super)` or `pub(crate)`, then `pub` for supported API. Preserve semver/public compatibility unless the user authorizes breaking changes.
- Prefer cohesive modules with a narrow interface and clear invariants over layers of pass-through wrappers. Split crates when an actual dependency boundary warrants it, not automatically.
- Recoverable errors should be returned, not ignored. Libraries should offer useful typed errors where appropriate; application-level context can be added at boundaries.

## Lint policy and gardening

Inspect local and workspace lint config and the supported toolchain. Start with specific, repeatedly observed problems. A strict policy is not universally correct: panics may be justified in tests or impossible states; low-level crates may need documented unsafe code. In a workspace, `[workspace.lints.*]` requires `[lints] workspace = true` in participating packages. Do not add conflicting lint tables or assume every package inherits them.

Use `disallowed_methods` / `disallowed_types` only for APIs with a clear project-specific replacement. A global restriction on `std::thread::sleep` may be wrong for synchronous programs. A ban on `tokio::spawn` needs a project-approved task supervisor. Clippy config syntax and lint availability depend on the toolchain. Validate policies by checking actual positive and negative examples. Do not add broad suppression to avoid noise.

Use `cargo tree`, compiler warnings, Clippy and, if already available, `cargo machete` or `cargo udeps` to investigate redundant dependencies; optional tools can report false positives. Inspect generated code, features, macros and build scripts before removal. Remove outdated examples and duplicate implementations only within the task scope.
