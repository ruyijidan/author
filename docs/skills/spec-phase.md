# spec-phase

> 这是由 `scripts/generate_skill_docs.py` 自动生成的说明页。

## 这个 skill 是做什么的

只跑前半流程：初始化上下文 → constitution → spec → clarify → plan → G_SPEC，之后停止，不进入 tasks 或实现。

## 它在流程里的位置

- 分类：入口与总编排
- 说明：从哪里开始，以及如何把一次需求推进完整流程。

## 你使用它时通常会看到什么

- 标题：`spec-phase：规格前半流程`
- 是否有 Gate：有，阅读时要特别关注审批或停顿点。
- 是否可能产出文档：会，文档中提到了可能写入的路径。

## 可能涉及的输出路径

- `specs/constitution.md`
- `specs/<NNN>-<feature-name>/`
- `specs/<NNN>-<feature-name>/spec.md`
- `specs/<NNN>-<feature-name>/plan.md`
- `specs/<NNN>-<feature-name>/g-spec-review.md`

## 可能的下一个 skill

- `speckit-specify`
- `speckit-clarify`
- `speckit-plan`

## 源文件

- [`skills/spec-phase/SKILL.md`](/data/ji/code/author/skills/spec-phase/SKILL.md:1)
