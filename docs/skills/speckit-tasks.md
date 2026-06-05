# speckit-tasks

> 这是由 `scripts/generate_skill_docs.py` 自动生成的说明页。

## 这个 skill 是做什么的

Generate an actionable, dependency-ordered tasks.md for the feature based on available design artifacts.

## 它在流程里的位置

- 分类：方案与任务阶段
- 说明：把需求转成技术方案和可执行任务。

## 你使用它时通常会看到什么

- 标题：`speckit-tasks`
- 是否有 Gate：没有明显的硬 Gate，通常可连续执行。
- 是否可能产出文档：未明显声明固定产物路径，更多是过程型 skill。

## 可能涉及的输出路径

- `.specify/extensions.yml`
- `.specify/scripts/bash/setup-tasks.sh --json`
- `is a list of document names/relative paths available under`
- `.specify/templates/tasks-template.md`
- `{FEATURE_DIR}/tasks.md`
- `- [ ] T005 [P] Implement authentication middleware in src/middleware/auth.py`
- `- [ ] T012 [P] [US1] Create User model in src/models/user.py`
- `- [ ] T014 [US1] Implement UserService in src/services/user_service.py`

## 可能的下一个 skill

- 未从文档中识别到明确的下游 skill

## 源文件

- [`skills/speckit-tasks/SKILL.md`](/data/ji/code/author/skills/speckit-tasks/SKILL.md:1)
