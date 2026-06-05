# Documentation Experience Proposal for author

## Goal

Make `author` easier to discover, start, and trust for first-time users without weakening its skill-first architecture.

The main idea is:

1. Keep `skills/*/SKILL.md` as the agent-facing source of truth
2. Add a thin human-facing documentation layer
3. Generate as much of that layer as possible from skill metadata and structure

This keeps the repository aligned with its current philosophy while improving usability.

## Current Experience Gaps

### 1. The repository explains the philosophy better than the first run

`README.md` communicates the idea well, but a new user still has to infer:

- what happens after `/dev-flow`
- which artifacts will be created
- where human approval is required
- how the major skills relate to each other

### 2. Skill docs are strong for agents, heavy for humans

Many `SKILL.md` files are optimized for execution discipline, not fast human scanning. They are valuable, but they are not yet a smooth onboarding surface.

### 3. The flow is clear in theory but not always visible in interaction

The system has strong gates (`G1`, `G_SPEC`, `G2`), but users can still lose track of:

- current stage
- expected user action
- next artifact
- downstream skill transition

### 4. Output paths are not fully normalized

There are traces of more than one path convention across skills. That makes the system feel more like a toolkit than a cohesive product.

## Product Direction

Treat documentation as a two-layer system:

### Layer 1: Agent-facing source of truth

Existing `skills/*/SKILL.md` files remain authoritative for behavior.

### Layer 2: Human-facing derived documentation

Add a generated and curated docs layer that answers:

- What is this skill for?
- When should I use it?
- What will it create?
- What decision will I be asked to make?
- What comes next?

This lets `author` stay skill-native while becoming easier to operate as a product.

## Proposed Information Architecture

Add a new top-level `docs/` directory:

```text
docs/
  quickstart.md
  first-session.md
  faq.md
  skills/
    index.md
    dev-flow.md
    brainstorming.md
    ...
```

### `docs/quickstart.md`

Purpose: get a new user from install to first successful run in 5 minutes.

Should include:

- install command
- expected environment
- first recommended command
- what files will be created
- when the user must respond
- common first-run mistakes

### `docs/first-session.md`

Purpose: walk through one tiny example end to end.

Should include:

- user request
- expected sequence of skills
- generated artifacts
- example gate approvals
- final outcome

### `docs/faq.md`

Purpose: reduce resistance to the workflow.

Suggested questions:

- Why not just write code directly?
- Why is brainstorming required?
- When can plan generation be skipped?
- Why are there multiple review gates?
- What should I do if the flow feels too heavy?

### `docs/skills/index.md`

Purpose: serve as the main skills catalog.

Should group skills by role:

- entrypoint
- specification
- execution
- verification
- review
- support utilities

Each entry should link to a per-skill human-readable page.

## Skill Catalog Generation

This is the highest-leverage change.

Create a small generator that scans `skills/*/SKILL.md` and produces:

- `docs/skills/index.md`
- one page per skill under `docs/skills/`

### Fields to extract automatically

From frontmatter and body:

- `name`
- `description`
- first heading
- whether the skill declares a hard gate
- mentioned output paths
- mentioned downstream skill names
- presence of example sections

### Suggested derived fields

These can be inferred by lightweight parsing rules:

- `category`
  - entrypoint, planning, execution, review, verification, support
- `has_gate`
  - true if `HARD-GATE`, `Gate`, or explicit approval language appears
- `creates_artifacts`
  - true if file-writing paths are referenced
- `next_step`
  - inferred from phrases like "invoke X skill" or "next step"

### Human-facing skill page template

Each generated page should look like:

1. What this skill is for
2. When it appears in the workflow
3. What it may ask from you
4. What files it may create
5. What happens next
6. Link to source `SKILL.md`

This page should be short and readable. It should not duplicate the entire `SKILL.md`.

## Recommended Skill Metadata Enhancements

To make documentation generation more reliable, add optional frontmatter fields to future skills:

```yaml
name: dev-flow
description: Use when starting a new feature or substantial change from a high-level request
human-summary: Orchestrates the full author workflow from idea to verified implementation
category: entrypoint
creates:
  - specs/<NNN>-<feature-name>/design.md
  - specs/<NNN>-<feature-name>/spec.md
  - specs/<NNN>-<feature-name>/plan.md
requires-approval:
  - G1
  - G_SPEC
  - G2
next-skills:
  - brainstorming
  - speckit-specify
  - speckit-plan
```

These fields should be optional at first. The generator can fall back to heuristic parsing for existing skills.

## Interaction UX Improvements

Documentation alone will help, but a few behavior changes would improve the lived experience further.

### 1. Standard stage header

Major workflow skills should emit a compact header like:

```text
Stage: G_SPEC review
You need to: approve spec and plan, or request changes
Current artifact: specs/004-example/plan.md
Next step: task generation
```

This reduces ambiguity during long sessions.

### 2. Standard artifact summary

Whenever a skill writes files, it should summarize:

- what was created
- where it was written
- whether user review is required

### 3. Standard transition message

When one skill hands off to another, the user should see a short explicit transition:

- current skill complete
- next skill
- reason for handoff

## Can author Use Its Own Skills To Build This?

Yes, and it should.

Recommended approach:

1. Use `dev-flow` to define the documentation improvement as a feature
2. Use `writing-skills` to refine any new or updated documentation-related skills
3. Keep generated docs derived from `SKILL.md`, not manually duplicated from it

That creates a strong dogfooding loop:

- `author` explains workflows through skills
- then uses those workflows to improve its own product surface

## Phased Rollout

### Phase 1: Fastest user-facing win

- add `docs/quickstart.md`
- add `docs/first-session.md`
- add `docs/faq.md`
- add `docs/skills/index.md` manually for the first version

This gives immediate onboarding value with very low technical risk.

### Phase 2: Generate the skills catalog

- add a small script to scan `skills/*/SKILL.md`
- generate `docs/skills/index.md`
- generate one human-readable page per skill

This improves consistency and reduces documentation drift.

### Phase 3: Normalize metadata and interaction outputs

- add optional frontmatter fields to core skills
- standardize stage headers
- standardize artifact summaries
- standardize skill transitions

This makes the product feel coherent, not just powerful.

## Prioritization

If only one thing should be built next, build the generated skills catalog.

Why:

- highest discoverability gain
- low implementation complexity
- low maintenance burden
- directly uses the repository's existing source of truth
- creates a base for quickstart and FAQ cross-linking

## Success Criteria

This proposal is successful if a new user can answer these questions within a few minutes:

- What command should I run first?
- What will `author` do after that?
- When do I need to approve something?
- Which files will appear?
- Which skill should I read if I get stuck at a step?

If the repository can answer those questions without requiring a user to read multiple full `SKILL.md` files, the documentation experience has materially improved.
