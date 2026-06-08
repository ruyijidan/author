---
name: spec-phase
description: "只跑前半流程：初始化上下文 → constitution → spec → clarify → plan → G_SPEC，之后停止，不进入 tasks 或实现。"
argument-hint: "功能/需求描述，或说明要在当前项目中只做 planning-only 规格流程"
user-invocable: true
---

# spec-phase：规格前半流程

把一次需求推进到“可评审、可拍板、可开工”，但**停在开工前**。

这不是完整的 `dev-flow`。它只覆盖：

`intro-and-setup -> constitution -> specify -> clarify -> plan -> G_SPEC -> stop`

不会进入：

- `speckit-tasks`
- `subagent-driven-development`
- `spec-merge`

## 交互输出约定

### 1. 阶段头

进入每个主要步骤前，输出：

```text
当前阶段：{阶段名}
当前目标：{本阶段要解决的问题}
你现在需要：{等待 / 回答问题 / 审批 / 提修改意见}
当前产物：{如已存在则列出；没有则写“暂无”}
下一步：{预计下一步}
```

### 2. 交接提示

一个步骤完成、准备切到下一个步骤时，输出：

```text
本阶段完成：{完成内容}
产物位置：{产物路径，若有}
下一步：{下一个 skill 或步骤}
原因：{为什么进入下一步}
```

### 3. 停止提示

`G_SPEC` 完成后，必须明确说明：

```text
spec-phase 到此结束。
当前不会继续进入 tasks、implementation 或 spec-merge。
如果需要继续开工，请明确要求进入实现阶段。
```

## 路径约定

默认使用以下路径：

| 产物 | 路径 |
|------|------|
| 项目宪章 | `specs/constitution.md` |
| 功能规格目录 | `specs/<NNN>-<feature-name>/` |
| spec.md | `specs/<NNN>-<feature-name>/spec.md` |
| plan.md | `specs/<NNN>-<feature-name>/plan.md` |
| G_SPEC 评审 | `specs/<NNN>-<feature-name>/g-spec-review.md` |

## Step 1：Intro & Setup

先输出阶段头：

```text
当前阶段：初始化与上下文确认
当前目标：确认当前项目、技术栈、产物位置，以及这次只跑 planning-only 流程
你现在需要：通常等待；如项目目标或约束不清则补充
当前产物：暂无
下一步：constitution
```

本步要确认：

- 当前项目是什么
- 这次只跑 `spec-phase`
- 产物放在 `specs/` 下
- 功能目标或需求描述是什么

若用户没有给出清晰需求描述，先要求补一句功能描述再继续。

## Step 2：Constitution

先输出阶段头：

```text
当前阶段：项目宪章
当前目标：确定这次规划必须遵守的产品、UX、工程原则
你现在需要：通常等待；如原则不清则补充或审批
当前产物：`specs/constitution.md`（如存在则复用）
下一步：需求规格
```

处理规则：

- 若 `specs/constitution.md` 已存在，先读取并复用
- 若不存在，则优先基于当前 skill 目录下的 `constitution-template.md` 生成第一版
- 若当前需求需要新增约束，可在继续前更新该文件

最低覆盖：

- 产品原则
- UX 原则
- 工程原则
- 禁止项

完成后输出交接提示。

## Step 3：需求规格

先输出阶段头：

```text
当前阶段：需求规格
当前目标：把需求整理成清晰、可验证的 spec
你现在需要：通常等待；若出现澄清问题则回答
当前产物：`specs/constitution.md`
下一步：歧义消除或技术方案
```

调用 `speckit-specify` skill。

将用户给出的功能描述作为输入，生成 `spec.md`。

完成后输出交接提示。

## Step 4：歧义消除

先输出阶段头：

```text
当前阶段：歧义消除
当前目标：补齐 spec 中仍然含糊或冲突的部分
你现在需要：回答澄清问题
当前产物：`specs/<NNN>-<feature-name>/spec.md`
下一步：技术方案
```

仅当 `spec.md` 中仍存在 `[NEEDS CLARIFICATION]` 或关键边界不清时，调用 `speckit-clarify` skill。

无歧义则直接跳过本步。

## Step 5：技术方案

先输出阶段头：

```text
当前阶段：技术方案
当前目标：把 spec 转成可评审的 plan
你现在需要：通常等待；如方案缺少关键前提则补充上下文
当前产物：`specs/<NNN>-<feature-name>/spec.md`
下一步：G_SPEC 规格评审
```

调用 `speckit-plan` skill，生成 `plan.md`。

完成后输出交接提示。

## Step 6：G_SPEC 规格评审

先输出阶段头：

```text
当前阶段：G_SPEC 规格评审
当前目标：确认需求、方案、影响、测试项和护栏是否足以允许后续开工
你现在需要：审批，或提出修改意见
当前产物：`spec.md`、`plan.md`
下一步：停止在 planning-only 阶段
```

使用固定评审结构，参考：

`g-spec-review-template.md`

必须覆盖：

- 需求是否明确
- 方案是否合理
- 预计改动范围
- 潜在影响
- 测试与验证补充项
- 护栏评审

并将评审结果写入：

`specs/<NNN>-<feature-name>/g-spec-review.md`

结论只能是：

- `PASS`
- `REVISE_SPEC`
- `REVISE_PLAN`
- `SPLIT_SCOPE`

## 结束规则

`G_SPEC` 完成后立即停止。

不要自动进入：

- `speckit-tasks`
- `subagent-driven-development`
- `spec-merge`

除非用户在下一步**明确要求**进入实现阶段。
