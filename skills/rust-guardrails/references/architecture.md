# Enforcing architecture in Cargo workspaces

For small projects, start with module visibility. For independent layers, consider crates with explicit allowed dependencies. Cargo rejects cyclic dependencies in many normal build scenarios but does not know the project's intended direction.

Example policy (adapt rather than imposing): domain has no dependency on application, infrastructure, or API; application may depend on domain; infrastructure may depend on domain/application; API composes the layers. Define how dev-dependencies, build-dependencies, optional dependencies and target-specific dependencies are treated.

For an existing workspace, an executable checker can read `cargo metadata --format-version 1 --no-deps --locked`, map workspace package identities and declared dependencies, and compare edges against a project-owned allowlist. For resolved feature/target-specific relationships use appropriate metadata options without `--no-deps`; inspect the resulting resolve graph. Avoid relying only on dependency aliases or directory names. Account for renamed packages, target-specific dependencies and dev/build kinds.

Add a fixture that passes and one that fails with a forbidden edge. Print source crate, destination crate, dependency kind, and remediation. Wire the check into the existing verification workflow only when requested or within the approved change. Do not treat workspace membership alone as enforcement. For new or changed public API, consider compatibility checks such as `cargo-semver-checks` if already supported by the project.
