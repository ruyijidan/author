# dev-flow

> 这是由 `scripts/generate_skill_docs.py` 自动生成的说明页。

## 这个 skill 是做什么的

AI 辅助开发全流程编排。整合 brainstorming（方向）→ Spec Kit（规划）→ 规格评审→ subagent-driven-development（执行）→ spec-merge（知识沉淀）。人工 Gate 共 3-4 个。

## 它在流程里的位置

- 分类：入口与总编排
- 说明：从哪里开始，以及如何把一次需求推进完整流程。

## 你使用它时通常会看到什么

- 标题：`dev-flow：AI 辅助开发全流程`
- 是否有 Gate：有，阅读时要特别关注审批或停顿点。
- 是否可能产出文档：会，文档中提到了可能写入的路径。

## 可能涉及的输出路径

- `specs/<NNN>-<feature-name>/`
- `specs/<NNN>-<feature-name>/design.md`
- `specs/<NNN>-<feature-name>/spec.md`
- `specs/<NNN>-<feature-name>/plan.md`
- `specs/<NNN>-<feature-name>/tasks.md`
- `specs/product.md`
- `specs/tech.md`
- `specs/<NNN>-<feature-name>/spec-merge/specs-diff.md`

## 可能的下一个 skill

- `brainstorming`
- `speckit-specify`
- `speckit-clarify`
- `speckit-plan`
- `speckit-tasks`

## 源文件

- [`skills/dev-flow/SKILL.md`](/data/ji/code/author/skills/dev-flow/SKILL.md:1)
