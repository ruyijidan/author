# author — Claude Code Instructions

This repository contains the **author** development workflow skills.

## Skills directory

All skills are in `skills/`. When working in a project that uses author, skills are installed at `.claude/skills/`.

## Primary entry point

`/dev-flow` — triggers the full development workflow. Use this when building any new feature.

## Key gates (do not skip)

- **G1**: Human approves direction after brainstorming
- **G_SPEC**: Human confirms requirements are clear and technical plan is feasible — no implementation begins until this passes
- **G2**: Human confirms spec-merge diff before writing to product.md / tech.md

## When iterating on skills

Edit files directly in `skills/<skill-name>/SKILL.md`. Changes take effect immediately on next invocation.
