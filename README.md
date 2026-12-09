# Agent Skills

Reusable, evidence-oriented skills for software engineering agents. Each skill packages a bounded workflow, reference templates, and deterministic verification scripts in the standard `SKILL.md` format.

> [!NOTE]
> **Status:** Active early release. Skills define agent procedures and validation helpers; they do not bundle browser drivers, test runners, or runtime permissions. Your agent runtime must provide any required shell, browser, or subagent tools.

## Available Skills

| Skill | Summary | Entry Point |
| --- | --- | --- |
| `blind-app-testing` | Independently evaluate running applications using isolated black-box sessions, hidden holdout cases, deterministic assertions, and blinded scoring. | [`SKILL.md`](skills/blind-app-testing/SKILL.md) |
| `rust-guardrails` | Improve Rust code with compiler-enforced invariants, narrow APIs, Clippy policies, and evidence-driven verification. | [`SKILL.md`](skills/rust-guardrails/SKILL.md) |

## Installation

### Via Skills CLI

Install directly into your agent environment using the [Skills CLI](https://skills.sh/):

```sh
npx skills add v0ntr3n/agent-skills
```

To install a specific skill globally:

```sh
npx skills add v0ntr3n/agent-skills@blind-app-testing -g
```

### Manual Installation

Clone the repository and copy the full skill directory (preserving `references/` and `scripts/`) into your runtime's skills directory (for example, `.agents/skills/`):

```sh
git clone https://github.com/v0ntr3n/agent-skills.git
mkdir -p .agents/skills
cp -R agent-skills/skills/blind-app-testing .agents/skills/
```

## Quick Start

Ask your agent to run an evaluation against an authorized staging or local build, providing the target URL, user goals, test credentials, and constraints:

```text
Use the blind-app-testing skill to independently evaluate the staging app at
https://staging.example.com. Exercise the core user journeys, verify persistent
outcomes across reloads, and return an evidence-backed release recommendation.
Do not modify the application during evaluation.
```

To validate a structured JSON evaluation report against mandatory matrix and blocker gates (requires Python 3):

```sh
python3 skills/blind-app-testing/scripts/validate_report.py report.json
```

Exit codes: `0` = `PASS`, `1` = `FAIL`, `2` = `INCONCLUSIVE`, `3` = invalid report structure.

## Design Principles

- **Freeze criteria before testing:** Define rubrics, fixtures, and release gates before observing results.
- **Isolate contexts:** Separate building, test execution, and grading to reduce confirmation bias.
- **Prefer executable proof:** Use automated state checks and assertions over screenshots or UI claims.
- **Treat missing evidence as unknown:** Unexecuted or unverifiable checks never default to `PASS`.
- **Keep evaluation and remediation separate:** Convert confirmed defects into regression tests only after grading is locked.

## Repository Structure

```text
agent-skills/
├── LICENSE
├── README.md
└── skills/
    ├── blind-app-testing/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── protocol.md
    │   │   └── report-template.md
    │   └── scripts/
    │       └── validate_report.py
    └── rust-guardrails/
        ├── SKILL.md
        ├── README.md
        ├── assets/
        ├── evals/
        ├── references/
        └── scripts/
            └── verify.py
```

## Scope and Non-Goals

- Provides structured agent workflows, scoring rubrics, report templates, and a zero-dependency report validator.
- Does **not** replace browser automation frameworks, CI pipelines, penetration testing, or formal security audits.

## License

Licensed under the [MIT License](LICENSE).
