# author

Document first. Code follows.

**author** is an AI-native development workflow that separates intent from execution. You write specs and plans. AI builds, reviews, and ships.

## What it does

```
You define intent (design → spec → plan)
    ↓
AI reviews feasibility (G_SPEC gate)
    ↓
AI implements, tests, and reviews code
    ↓
You confirm knowledge is captured (spec-merge)
```

Traditional coding: you write code.
author: you author specifications. AI writes code.

## The workflow

| Step | What happens | Who |
|------|-------------|-----|
| brainstorming → design.md | Explore options, pick direction | Human approves (G1) |
| speckit-specify → spec.md | Lock down requirements | AI |
| speckit-plan → plan.md | Define technical approach | AI |
| G_SPEC review | Confirm requirements + feasibility | Human approves |
| speckit-tasks → tasks.md | Break into executable tasks | AI |
| subagent implementation | Build, test, review | AI (uninterrupted) |
| spec-merge | Capture what was learned | Human confirms (G2) |

Human decisions: **3 gates**. Everything else: AI.

## Install

```bash
./install.sh /path/to/your/project
```

This copies all skills into your project's `.claude/skills/` directory.

## Usage

```
/dev-flow describe what you want to build
```

If you only want the planning half and do not want to enter implementation yet:

```
/spec-phase describe what you want to plan
```

## Docs

If you are new to `author`, start here:

- [Quickstart](./docs/quickstart.md)
- [Specification template](./docs/templates/spec-template.md)
- [Plan template](./docs/templates/plan-template.md)
- [Constitution template](./docs/templates/constitution-template.md)
- [G_SPEC review template](./docs/templates/g-spec-review-template.md)
- [spec-phase vs dev-flow](./docs/spec-phase-vs-dev-flow.md)
- [Skills index](./docs/skills/index.md)
- [Documentation experience proposal](./docs/documentation-experience-proposal.md)

## Skills included

- `dev-flow` — the orchestration layer
- `spec-phase` — planning-only front-half flow
- `brainstorming` — direction exploration
- `speckit-specify/clarify/plan/tasks` — spec-kit suite
- `subagent-driven-development` — parallel AI execution
- `finishing-a-development-branch` — branch completion
- `test-driven-development` — TDD enforcement
- Supporting: `requesting-code-review`, `using-git-worktrees`, `verification-before-completion`, and more

## Regenerate Skill Docs

The human-readable skills catalog can be regenerated with:

```bash
python3 scripts/generate_skill_docs.py
```
