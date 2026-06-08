# spec-phase vs dev-flow

这两个流程不是互相替代，而是停在不同位置。

## 一句话区分

- `spec-phase`：只做前半段，停在 `G_SPEC`
- `dev-flow`：跑完整链路，直到实现、测试、review 和收口完成

## 流程对比

### spec-phase

固定走：

1. `constitution`
2. `speckit-specify`
3. `speckit-clarify`（按需）
4. `speckit-plan`
5. `G_SPEC`
6. 停止

不会进入：

- `speckit-tasks`
- `subagent-driven-development`
- `spec-merge`

### dev-flow

固定走：

1. `brainstorming`
2. `speckit-specify`
3. `speckit-clarify`（按需）
4. `speckit-plan`
5. `G_SPEC`
6. `speckit-tasks`
7. `subagent-driven-development`
8. `spec-merge`

## 什么时候用 spec-phase

适合这些情况：

- 你这次只想把方向、需求和方案整理清楚
- 你想先停在开工前，做一次正式评审
- 需求还没拍板，不适合直接进入实现
- 你想先开一个 planning-only 分支
- 你要把规范产物交给别人再决定是否继续做

## 什么时候用 dev-flow

适合这些情况：

- 你希望 AI 一路从需求推进到实现完成
- 你已经准备好让任务拆分和实现继续发生
- 你要把测试、review、知识沉淀也一起跑完
- 你这次不是只做 planning，而是要真正交付代码

## 如何选择

如果你现在问的是：

- “先把事情讲清楚”
  用 `spec-phase`
- “从想法一路做到交付”
  用 `dev-flow`

## 常见切换方式

最常见的方式是：

1. 先用 `spec-phase` 产出 `constitution.md`、`spec.md`、`plan.md`、`g-spec-review.md`
2. 评审通过后，再明确要求进入实现阶段
3. 这时再切到完整 `dev-flow`，或直接从后半段继续

## 推荐用法

如果你不确定现在是不是该开工，先用 `spec-phase`。

如果你已经明确这次目标就是交付代码，直接用 `dev-flow`。
