# Quickstart

这份文档是给第一次使用 `author` 的人准备的。

如果你只想知道三件事：

1. 怎么装
2. 怎么开始
3. 中间我需要在哪些地方做决定

那就看这一页就够了。

## 1. author 是干什么的

`author` 不是一个直接帮你写代码的 prompt 集合。

它更像一套人机协作开发流程：

- 你负责确认方向、需求和关键决策
- AI 负责生成规格、生成方案、拆任务、实现、测试和评审

最核心的一点是：

**先把要做什么说清楚，再进入实现。**

## 2. 安装

在 `author` 仓库根目录执行：

```bash
./install.sh /path/to/your/project
```

它会把所有 skills 复制到目标项目的：

```bash
.claude/skills/
```

## 3. 第一次怎么开始

进入你的项目后，直接从这句开始：

```text
/dev-flow 描述你想做的功能
```

例如：

```text
/dev-flow 给 CLI 增加一个 show-status 命令，用户可以快速查看当前仓库和执行环境状态
```

如果你这次只想先把方向、需求和方案跑清楚，不进入实现，可以改用：

```text
/spec-phase 给 CLI 增加一个 show-status 命令，先只完成宪章、spec、plan 和 G_SPEC 评审
```

## 4. 运行后会发生什么

`author` 默认会按这条链路推进：

1. `brainstorming`
   先把方向想清楚，产出 `design.md`
2. `speckit-specify`
   把需求写清楚，产出 `spec.md`
3. `speckit-plan`
   把技术方案写清楚，产出 `plan.md`
4. `G_SPEC`
   审核“需求是否明确、方案是否合理”
5. `speckit-tasks`
   把工作拆成任务
6. `subagent-driven-development`
   AI 连续实现、测试、review
7. `spec-merge`
   把这次真正落地的知识沉淀回主规范

如果你使用的是 `spec-phase`，则只会跑到这里：

1. `constitution`
   先确定这次规划必须遵守的原则
2. `speckit-specify`
   把需求写清楚，产出 `spec.md`
3. `speckit-clarify`
   如有歧义则继续澄清
4. `speckit-plan`
   把技术方案写清楚，产出 `plan.md`
5. `G_SPEC`
   审核“需求是否明确、方案是否合理、影响是否清楚”

然后停止，不进入 `tasks` 和实现。

现在这条主链已经开始统一交互提示。你在关键步骤通常会看到：

- 当前阶段
- 当前目标
- 你现在需要做什么
- 当前产物
- 下一步

也就是说，流程不再只是“内部换 skill”，而会显式告诉你现在走到哪里。

## 5. 你什么时候需要参与

大部分时间 AI 会自己往前跑，但有几个 Gate 你需要明确表态。

### G1：方向确认

发生在 brainstorming 之后。

你要判断：

- 方向是不是对的
- 有没有明显漏掉的重要约束

### G_SPEC：规格评审

发生在 `spec.md` 和 `plan.md` 准备好之后。

你要判断：

- 需求是不是已经讲清楚
- 方案是不是看起来可做

这一步可以直接参考：

[g-spec-review-template.md](/data/ji/code/author/docs/templates/g-spec-review-template.md:1)

现在的 `G_SPEC` 不只看“需求是否明确、方案是否合理”，也会一起看：

- 预计改动范围
- 潜在影响
- 需要补哪些测试与验证项

### G2：知识收口确认

发生在实现完成之后。

你要判断：

- 这次真正实现的内容有没有被正确沉淀
- 主规范是否需要更新

## 6. 生成的文件通常在哪

推荐统一放在：

```text
specs/<NNN>-<feature-name>/
```

常见文件包括：

- `design.md`
- `spec.md`
- `plan.md`
- `tasks.md`
- `spec-merge/specs-diff.md`

如果某些 skill 还保留旧路径约定，建议后续逐步统一到这套目录结构。

## 7. 第一次使用时最常见的误解

### 误解 1：我只是小改动，应该直接写代码

`author` 的思路不是“先写再说”，而是“先把意图说清楚再动手”。

小改动可以让 design、spec、plan 更短，但不建议直接跳过思考。

### 误解 2：`spec.md` 里顺便写方案就好了

不建议。

- `spec.md` 回答“要做什么”
- `plan.md` 回答“怎么做”

分开写，后面的评审才更清晰。

### 误解 3：G_SPEC 只是走形式

不是。

G_SPEC 是整条流程里最关键的止损点之一。很多返工，本质上都是在这个阶段没有把问题挑出来。

## 8. 建议第一次就配合使用的模板

如果你准备完整跑一次流程，建议同时看这几个模板：

- [constitution-template.md](/data/ji/code/author/docs/templates/constitution-template.md:1)
- [spec-template.md](/data/ji/code/author/docs/templates/spec-template.md:1)
- [plan-template.md](/data/ji/code/author/docs/templates/plan-template.md:1)
- [g-spec-review-template.md](/data/ji/code/author/docs/templates/g-spec-review-template.md:1)

如果你正在实际跑流程，也可以留意主链 skill 现在都在逐步统一下面这类提示：

- 阶段头
- Gate 固定回复格式
- 步骤完成后的交接提示

## 10. 什么时候用 spec-phase，什么时候用 dev-flow

如果你现在只想先把方向、需求、方案和 `G_SPEC` 跑完，不进入实现，用：

- [spec-phase vs dev-flow](./spec-phase-vs-dev-flow.md)

简单说：

- 只做 planning，用 `spec-phase`
- 要一路做到实现和收口，用 `dev-flow`

## 9. 一句话版使用建议

第一次使用时，不要追求“让 AI 立刻开始写代码”，而是追求：

**让 design、spec、plan 三层分别说清楚。**

这样后面的实现速度反而会更快，返工也会更少。
