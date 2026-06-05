---
name: dev-flow
description: "AI 辅助开发全流程编排。整合 brainstorming（方向）→ Spec Kit（规划）→ 规格评审→ subagent-driven-development（执行）→ spec-merge（知识沉淀）。人工 Gate 共 3-4 个。"
argument-hint: "功能/需求描述（可选，留空则由 brainstorming 引导）"
---

# dev-flow：AI 辅助开发全流程

把"你想做什么"变成"已实现并沉淀进主规范"，中间 AI 自律跑完，你只在真正需要决策时介入。

## 交互输出约定

为了让使用者始终知道流程走到哪里，`dev-flow` 在每个关键阶段都要主动输出统一提示。

### 1. 阶段头

进入每个主要步骤前，先输出：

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

### 3. Gate 提示

进入 Gate 时，必须明确告诉用户：

- 这是一个 Gate
- 这一步要判断什么
- 用户可以如何回复
- 不同回复会走向哪里

### 4. 回退提示

若流程不能继续，不要只说“需要修改”，而要明确指出：

- 回到哪一步
- 要改什么
- 改完后重新执行哪个 Gate

推荐格式：

```text
当前不建议继续进入下一步。
建议回到：{brainstorming / spec / plan / 拆小范围}
需要修改：
1. ...
2. ...

修改后：重新执行 {G1 / G_SPEC / G2}
```

## 人工 Gate 总览

| Gate | 时机 | 你要做什么 |
|------|------|-----------|
| **G1 方向确认** | Step 1 brainstorming 结束时 | 审 design doc，拍板方向 |
| **G_SPEC 规格评审** | Step 4 plan.md 生成后 | 确认需求清晰 + 技术方案可行 |
| **G2 specs 收口** | Step 7 实现完成后 | 审 specs diff，确认知识沉淀 |
| **G3 bug 确认**（可选）| 出现 bug 时 | 确认 bug 成立、边界清晰后继续 |

G1 和 G_SPEC 均为 **HARD-GATE**，未通过前任何实现动作均不得发生。

---

## 路径约定

| 产物 | 路径 |
|------|------|
| 功能规格目录 | `specs/<NNN>-<feature-name>/`（由 speckit-specify 创建） |
| design.md | `specs/<NNN>-<feature-name>/design.md` |
| spec.md | `specs/<NNN>-<feature-name>/spec.md` |
| plan.md | `specs/<NNN>-<feature-name>/plan.md` |
| tasks.md | `specs/<NNN>-<feature-name>/tasks.md` |
| 主产品规范 | `specs/product.md` |
| 主技术规范 | `specs/tech.md` |
| specs diff 存档 | `specs/<NNN>-<feature-name>/spec-merge/specs-diff.md` |

---

## 输出规范

向用户展示文件路径时：
- 路径**单独成行**，不与其他文字拼在同一行
- 路径后**不加句号**
- 使用 inline code 格式（反引号包裹）

示例：
```
✅ 正确：
Design doc 已提交到

`specs/004-modularize/design.md`

❌ 错误：
Design doc 已提交到 `specs/004-modularize/design.md`。
```

---

## Step 1：方向确认 〔G1 HARD-GATE〕

进入本步前，先输出阶段头：

```text
当前阶段：G1 方向确认
当前目标：确认功能方向、范围和设计思路是否成立
你现在需要：阅读 design 并审批，或提出修改意见
当前产物：design.md（生成后给出路径）
下一步：需求规格
```

**调用 `brainstorming` skill。**

按 brainstorming 完整流程执行：探索上下文 → 澄清问题（一次一个）→ 提出 2-3 种方案 → 展示 design → 用户审批 → 写 design doc。

**关键覆盖：**
- design doc 写到 `specs/<NNN>-<feature-name>/design.md`（不用 brainstorming 的默认路径 `docs/superpowers/specs/`）
- brainstorming 完成后**不调用 writing-plans**，直接进入 Step 2

G1 Gate 向用户展示时，使用固定格式：

```text
⏸ Gate：G1 方向确认

本次要确认：
1. 方向是否正确
2. 范围是否合适
3. 是否遗漏关键约束

你可以这样回复：
- 同意，继续
- 先改 design
- 拆小再继续
```

G1 Gate 通过条件：用户明确说"同意"/"ok"/"继续"，或主动要求跳到下一步。

G1 通过后，输出交接提示：

```text
本阶段完成：设计方向已确认
产物位置：`specs/<NNN>-<feature-name>/design.md`
下一步：进入需求规格阶段
原因：先把要做什么写清楚，再进入技术方案
```

---

## Step 2：需求规格 〔无 Gate〕

进入本步前，先输出阶段头：

```text
当前阶段：需求规格
当前目标：把功能目标整理成清晰、可验证的 spec
你现在需要：通常等待；若出现澄清问题则回答
当前产物：`specs/<NNN>-<feature-name>/design.md`
下一步：歧义消除或技术方案
```

**调用 `speckit-specify` skill。**

将 design doc 中的功能目标作为 feature description 传入 speckit-specify。

speckit-specify 自动：
- 在 `specs/<NNN>-<feature-name>/` 创建目录
- 生成 `spec.md`（功能要求、场景、成功标准）
- 生成 `checklists/requirements.md` 并自我校验

若 spec.md 含 `[NEEDS CLARIFICATION]` 标记，speckit-specify 会自动提出问题并等待你的选择——回答即可，这不算额外 Gate，是规格自洁过程。

Step 2 完成后，输出交接提示：

```text
本阶段完成：需求规格已生成
产物位置：`specs/<NNN>-<feature-name>/spec.md`
下一步：若有歧义则进入澄清，否则进入技术方案
原因：先确保需求没有歧义，再决定怎么实现
```

---

## Step 3：歧义消除 〔按需，无 Gate〕

进入本步前，先输出阶段头：

```text
当前阶段：歧义消除
当前目标：补齐 spec 中仍然含糊或冲突的部分
你现在需要：回答澄清问题
当前产物：`specs/<NNN>-<feature-name>/spec.md`
下一步：技术方案
```

**仅当 spec.md 仍有未解决的歧义时，调用 `speckit-clarify` skill。**

判断标准：spec.md 中是否还有 `[NEEDS CLARIFICATION]` 标记，或者功能边界描述存在互相矛盾之处。

无歧义则跳过此步，直接进入 Step 4。

若执行了 Step 3，完成后输出交接提示：

```text
本阶段完成：规格中的主要歧义已处理
产物位置：`specs/<NNN>-<feature-name>/spec.md`
下一步：进入技术方案阶段
原因：需求已经足够清楚，可以开始设计落地路径
```

---

## Step 4：技术方案 〔无 Gate〕

进入本步前，先输出阶段头：

```text
当前阶段：技术方案
当前目标：把 spec 转成可落地的 plan
你现在需要：通常等待；若方案缺少前提则补充上下文
当前产物：`specs/<NNN>-<feature-name>/spec.md`
下一步：G_SPEC 规格评审
```

**调用 `speckit-plan` skill。**

基于 spec.md 生成 `plan.md`：技术选型、模块划分、接口设计、风险点。AI 自主生成，无 Gate。

**轻量 issue 的跳过条件：** 若功能改动局限于 1-2 个文件且逻辑简单，可跳过 speckit-plan，直接进入 Step 4.5（G_SPEC 仅评审 spec.md）。跳过时在对话中注明"因改动范围小跳过 plan"。

若生成了 `plan.md`，完成后输出交接提示：

```text
本阶段完成：技术方案已生成
产物位置：`specs/<NNN>-<feature-name>/plan.md`
下一步：进入 G_SPEC 规格评审
原因：需求和方案都已具备，可以判断是否允许开工
```

若跳过 `plan.md`，也要明确说明：

```text
本阶段说明：本次改动范围小，已跳过 plan.md
下一步：进入 G_SPEC（仅评审 spec.md）
原因：本次变更局限于 1-2 个文件且逻辑简单，但仍需要需求确认
```

---

## Step 4.5：规格评审 〔G_SPEC HARD-GATE〕

对 spec.md（需求）和 plan.md（技术方案）进行联合评审，在进入实现前确认两者均无重大问题。

进入本步前，先输出阶段头：

```text
当前阶段：G_SPEC 规格评审
当前目标：确认需求已经明确，方案已经合理
你现在需要：审批，或指出要回退修改的部分
当前产物：`specs/<NNN>-<feature-name>/spec.md`、`specs/<NNN>-<feature-name>/plan.md`（若有）
下一步：任务拆解
```

**AI 自动输出评审结论，格式如下：**

```
⏸ Gate：G_SPEC 规格评审

本次要确认：
1. 需求是否已经明确
2. 方案是否合理可做
3. 预计改动范围是否清楚
4. 潜在影响是否已分析
5. 测试与验证补充项是否充分

### 需求评审（spec.md）
- [ ] 所有 FR 可测试、无歧义
- [ ] 场景覆盖边界情况
- [ ] spec.md 与 design.md 目标一致，无矛盾
- [ ] 实现范围无隐性扩大

### 技术方案评审（plan.md）
- [ ] 技术选型可行，无明显遗漏依赖
- [ ] 主要风险已识别
- [ ] 接口/模块划分与需求对齐
- [ ] 验证方式已定义

### 预计改动范围评审
- [ ] 主要改动模块、目录或文件范围已列清楚
- [ ] 关键入口点和关键依赖点已识别
- [ ] 是否涉及公共接口、共享组件、核心流程已经说明

预计改动范围：
- 列出预计会改动的模块、目录、文件类型或关键入口

### 潜在影响评审
- [ ] 对现有功能的潜在影响已分析
- [ ] 对上下游模块或调用方的影响已分析
- [ ] 对兼容性、性能、权限、配置或数据的影响已分析

潜在影响：
- 列出这次改动可能影响的功能、用户、模块或运行路径

### 测试与验证补充项评审
- [ ] 需要新增或修改的测试类型已列清楚
- [ ] 主流程、边界情况、异常情况验证项已覆盖
- [ ] 回归风险较高的旧功能已列入验证范围

需要补充的测试项：
- 自动化测试：
  - 列出需要新增或修改的测试
- 手动验证：
  - 列出需要人工验证的路径
- 回归检查：
  - 列出需要重点回归的已有能力

### 你可以这样回复
- 同意，继续
- 先改 spec
- 先改 plan
- 拆小再继续

**结论**：✅ 通过 / ❌ 有问题（列出具体条目）

---
👉 通过后进入任务拆解；有问题请说明修正方向。
```

G_SPEC Gate 通过条件：用户明确说"同意"/"ok"/"继续"。

**若评审发现问题**：
- 需求问题 → 返回 Step 2/3 修正 spec.md，修正后重新执行 G_SPEC 评审
- 技术方案问题 → 返回 Step 4 修正 plan.md，修正后重新执行 G_SPEC 评审

**轻量 issue 的跳过条件：** 若 Step 4 已跳过 speckit-plan（改动范围极小），G_SPEC 仅评审 spec.md 需求部分，plan.md 评审项略过。

G_SPEC 通过后，输出交接提示：

```text
本阶段完成：规格评审已通过
产物位置：`specs/<NNN>-<feature-name>/spec.md`、`specs/<NNN>-<feature-name>/plan.md`
下一步：进入任务拆解
原因：现在可以把已确认的范围拆成可执行任务
```

---

## Step 5：任务拆解 〔无 Gate〕

进入本步前，先输出阶段头：

```text
当前阶段：任务拆解
当前目标：把已通过评审的需求和方案拆成可执行任务
你现在需要：通常等待
当前产物：`specs/<NNN>-<feature-name>/spec.md`、`specs/<NNN>-<feature-name>/plan.md`
下一步：实现
```

**调用 `speckit-tasks` skill。**

基于 spec.md 和 plan.md（若存在）生成 `tasks.md`：按依赖顺序排列的可执行任务清单，每条任务有明确的完成标准。

Step 5 完成后，输出交接提示：

```text
本阶段完成：任务清单已生成
产物位置：`specs/<NNN>-<feature-name>/tasks.md`
下一步：进入实现阶段
原因：现在已经可以按任务顺序连续执行
```

---

## Step 6：实现 〔无 Gate，AI 连续执行〕

进入本步前，先输出阶段头：

```text
当前阶段：实现
当前目标：按任务清单连续实现、测试和评审
你现在需要：通常等待；仅在 NEEDS_CONTEXT、BLOCKED 或 G3 bug 时介入
当前产物：`specs/<NNN>-<feature-name>/tasks.md`
下一步：specs 收口
```

**调用 `subagent-driven-development` skill。**

传入 `tasks.md` 路径。subagent-driven-development 自动：
- 为每个任务 dispatch 独立 implementer subagent（携带 TDD 铁律）
- 每个任务完成后经过 spec compliance review + code quality review
- 全部任务完成后执行 final code review

**执行期间不要打断 AI。** 只有三种情况需要你介入：
1. Implementer 状态为 `NEEDS_CONTEXT`——提供缺失信息
2. Implementer 状态为 `BLOCKED`——判断原因并指示
3. 出现 G3 bug（详见附录）

subagent-driven-development 完成后调用 `finishing-a-development-branch` skill 收尾（代码 review、分支归并确认）。

Step 6 完成后，输出交接提示：

```text
本阶段完成：实现、测试和代码评审已完成
产物位置：代码改动、验证结果、相关提交记录
下一步：进入 specs 收口
原因：现在需要把这次真正落地的知识沉淀回主规范
```

---

## Step 7：specs 收口 〔G2 Gate〕

进入本步前，先输出阶段头：

```text
当前阶段：G2 收口确认
当前目标：确认这次已实现的知识如何写回主规范
你现在需要：审批 specs diff，或提出修改意见
当前产物：specs diff、`specs/product.md`、`specs/tech.md`
下一步：落盘归档
```

实现完成后，执行 spec-merge 流程（内联，无需调用 issue-run）。

### 7.1 收集本次实现的事实

读取以下内容：

| 来源 | 目的 |
|------|------|
| `specs/<NNN>-<feature-name>/spec.md` | 功能要求基线 |
| `specs/<NNN>-<feature-name>/plan.md`（如有）| 技术决策记录 |
| `specs/<NNN>-<feature-name>/tasks.md` | 实现范围 |
| `git log --oneline`（本次实现的 commits）| 确认实际落地内容 |

**只沉淀已实现并通过 review 的事实。** 未实现的想法、方案讨论、开放问题不写入主规范。

### 7.2 对照主规范，判断变更范围

读取（不存在视为首次创建）：
- `specs/product.md`
- `specs/tech.md`

判断本次需要做哪种变更：

| 情况 | 操作 |
|------|------|
| 文件不存在 | 创建文件，写入首个能力/模块 H2 章节 |
| 新增产品能力 | 在 `specs/product.md` 末尾追加新 `## {能力名}` |
| 已有能力变更 | 在对应 H2 下修改，不得创建同名第二个 H2 |
| 能力下架 | 标题前加 `[已废弃]`，章节顶部注明日期+原因+替代能力 |
| 技术模块变更 | 同上策略作用于 `specs/tech.md` |
| 无需变更 | 输出"无 specs 变更"并说明原因，直接跳到 7.4 |

### 7.3 生成 specs diff（不落盘）

对每个需要更新的规范文件，生成 diff 供人确认：

```
=== specs diff：specs/product.md ===
来源：specs/<NNN>-<feature-name>/spec.md（已通过 code review）
冲突检查：{无冲突 / 与主规范 {章节名} 存在冲突：{说明}}

[ADDED] ## {新能力名}
{新增内容}

[MODIFIED] ## {已有能力名}
- 原：{旧内容摘要}
+ 新：{新内容摘要}
```

来源产物和冲突检查两个字段均为必填，不得省略。

### 7.4 🔴 G2 Gate：你确认 specs diff

```
⏸ Gate：G2 specs 收口

本次要确认：
1. 这次真正实现的内容是否被正确描述
2. 主规范是否应该这样更新

{上面生成的 diff，或"无 specs 变更：{原因}"}

---
👉 确认后我会：将 diff 写入 specs/product.md 和/或 specs/tech.md，并将 diff 存档到 specs/<NNN>/spec-merge/specs-diff.md

你可以这样回复：
- 同意，继续
- 先改 diff
- 本次不应更新主规范（请说明原因）
```

**G2 Gate 不可跳过。** 无 specs 变更时也必须走 Gate 确认结论。

### 7.5 落盘

用户确认后：
1. 将新版内容写入 `specs/product.md` 和/或 `specs/tech.md`
2. 将确认后的 diff 原文（含来源产物和冲突检查记录）写入 `specs/<NNN>-<feature-name>/spec-merge/specs-diff.md`
3. 输出完成摘要：更新了哪些 H2 章节

最终完成时，输出：

```text
本阶段完成：specs 收口已完成
产物位置：`specs/product.md`、`specs/tech.md`、`specs/<NNN>-<feature-name>/spec-merge/specs-diff.md`
下一步：流程结束
原因：这次变更已经完成实现与知识沉淀闭环
```

---

## 流程全图

```
用户 → /dev-flow <描述>
         │
         ▼
[G1] brainstorming ──→ design.md ──→ 你审批
         │
         ▼
     speckit-specify ──→ spec.md
         │
         ▼（有歧义才执行）
     speckit-clarify
         │
         ▼
     speckit-plan ──→ plan.md（轻量 issue 可跳过）
         │
         ▼
[G_SPEC] 规格评审 ──→ 需求清晰 + 技术方案可行 ──→ 你确认
         │
         ▼
     speckit-tasks ──→ tasks.md
         │
         ▼
     subagent-driven-development（AI 连续执行）
     └── per task: implement → spec review → quality review
     └── final: code review → finishing-a-development-branch
         │
         ▼
[G2] spec-merge ──→ 你审 specs diff ──→ specs/product.md + tech.md 更新
```

---

## 附录：G3 bug 处理

当 subagent 在实现过程中发现 bug（而非新功能缺失）时：

1. AI 暂停当前任务，向你描述 bug：现象、复现路径、影响范围
2. **G3 Gate**：你确认 bug 成立且边界清晰后，AI 继续
3. AI 就地修复，通过 spec compliance review 后继续下一任务

G3 是动态 Gate，只在实际遇到 bug 时触发。正常流程不经过 G3。

---

## 跳过规则汇总

| 步骤 | 可跳过条件 |
|------|-----------|
| Step 3 speckit-clarify | spec.md 无歧义 |
| Step 4 speckit-plan | 改动局限于 1-2 文件且逻辑简单 |
| Step 4.5 G_SPEC（plan.md 部分）| Step 4 已跳过时，仅评审 spec.md |
| 其余步骤 | **不可跳过** |
