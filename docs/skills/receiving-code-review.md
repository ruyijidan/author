# receiving-code-review

> 这是由 `scripts/generate_skill_docs.py` 自动生成的说明页。

## 这个 skill 是做什么的

Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requires technical rigor and verification, not performative agreement or blind implementation

## 它在流程里的位置

- 分类：质量、验证与调试
- 说明：在写代码、调试和声称完成前，加上纪律和证据。

## 你使用它时通常会看到什么

- 标题：`Code Review Reception`
- 是否有 Gate：没有明显的硬 Gate，通常可连续执行。
- 是否可能产出文档：未明显声明固定产物路径，更多是过程型 skill。

## 可能涉及的输出路径

- `gh api repos/{owner}/{repo}/pulls/{pr}/comments/{id}/replies`

## 可能的下一个 skill

- 未从文档中识别到明确的下游 skill

## 源文件

- [`skills/receiving-code-review/SKILL.md`](/data/ji/code/author/skills/receiving-code-review/SKILL.md:1)
