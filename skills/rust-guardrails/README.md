# rust-guardrails

Portable Agent Skills directory for Rust implementation, review and verification.

Copy the complete `rust-guardrails/` folder into the skills directory supported by your coding agent (for example `.agents/skills/` in Google Antigravity). Invoke it by name or ask the agent to use it for a Rust task. Do not copy only SKILL.md if you want the helper and references.

Sources and inspiration:
- Google Gemini CLI: https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills-best-practices.md
- Google Antigravity: https://antigravity.google/docs/skills/
- Lauren Tan, All Code Is Slop (Except Mine): https://www.youtube.com/watch?v=O_zcc6Xl12g
- Lauren Tan, engineering techniques: https://x.com/poteto/status/2130046873268334977
- Rust Clippy: https://doc.rust-lang.org/clippy/lint_configuration.html

This is an independently authored adaptation, not an official skill from Google or Lauren Tan. The sample lint settings are optional. The helper executes repository Cargo commands, which may run build scripts, tests, and dependency fetches; use trusted repositories and appropriate sandbox/network permissions. `--offline` restricts Cargo dependency access but does not sandbox arbitrary build scripts or tests. The helper does not install Rust or additional tools. Evals are scenario specifications, not results.
