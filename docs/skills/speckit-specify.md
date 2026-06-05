# speckit-specify

> 这是由 `scripts/generate_skill_docs.py` 自动生成的说明页。

## 这个 skill 是做什么的

Create or update the feature specification from a natural language feature description.

## 它在流程里的位置

- 分类：方向与需求阶段
- 说明：把方向、范围和需求先讲清楚，再进入实现。

## 你使用它时通常会看到什么

- 标题：`speckit-specify`
- 是否有 Gate：没有明显的硬 Gate，通常可连续执行。
- 是否可能产出文档：会，文档中提到了可能写入的路径。

## 可能涉及的输出路径

- `.specify/extensions.yml`
- `hook ran successfully in the Pre-Execution Checks above, it will have created/switched to a git branch and output JSON containing`
- `.specify/init-options.json`
- `specs/<directory-name>`
- `.specify/templates/spec-template.md`
- `SPECIFY_FEATURE_DIRECTORY/spec.md`
- `.specify/feature.json`
- `specs/003-user-auth`

## 可能的下一个 skill

- 未从文档中识别到明确的下游 skill

## 源文件

- [`skills/speckit-specify/SKILL.md`](/data/ji/code/author/skills/speckit-specify/SKILL.md:1)
