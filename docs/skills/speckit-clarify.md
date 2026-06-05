# speckit-clarify

> 这是由 `scripts/generate_skill_docs.py` 自动生成的说明页。

## 这个 skill 是做什么的

Identify underspecified areas in the current feature spec by asking up to 5 highly targeted clarification questions and encoding answers back into the spec.

## 它在流程里的位置

- 分类：方向与需求阶段
- 说明：把方向、范围和需求先讲清楚，再进入实现。

## 你使用它时通常会看到什么

- 标题：`speckit-clarify`
- 是否有 Gate：没有明显的硬 Gate，通常可连续执行。
- 是否可能产出文档：未明显声明固定产物路径，更多是过程型 skill。

## 可能涉及的输出路径

- `.specify/extensions.yml`
- `.specify/scripts/bash/check-prerequisites.sh --json --paths-only`
- `mode /`

## 可能的下一个 skill

- 未从文档中识别到明确的下游 skill

## 源文件

- [`skills/speckit-clarify/SKILL.md`](/data/ji/code/author/skills/speckit-clarify/SKILL.md:1)
