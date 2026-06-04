---
name: dev-flow
description: "AI 辅助开发全流程编排。整合 brainstorming（方向）→ Spec Kit（规划）→ 规格评审→ subagent-driven-development（执行）→ spec-merge（知识沉淀）。人工 Gate 共 3-4 个。"
argument-hint: "功能/需求描述（可选，留空则由 brainstorming 引导）"
---

# dev-flow：AI 辅助开发全流程

把"你想做什么"变成"已实现并沉淀进主规范"，中间 AI 自律跑完，你只在真正需要决策时介入。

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

**调用 `brainstorming` skill。**

按 brainstorming 完整流程执行：探索上下文 → 澄清问题（一次一个）→ 提出 2-3 种方案 → 展示 design → 用户审批 → 写 design doc。

**关键覆盖：**
- design doc 写到 `specs/<NNN>-<feature-name>/design.md`（不用 brainstorming 的默认路径 `docs/superpowers/specs/`）
- brainstorming 完成后**不调用 writing-plans**，直接进入 Step 2

G1 Gate 通过条件：用户明确说"同意"/"ok"/"继续"，或主动要求跳到下一步。

---

## Step 2：需求规格 〔无 Gate〕

**调用 `speckit-specify` skill。**

将 design doc 中的功能目标作为 feature description 传入 speckit-specify。

speckit-specify 自动：
- 在 `specs/<NNN>-<feature-name>/` 创建目录
- 生成 `spec.md`（功能要求、场景、成功标准）
- 生成 `checklists/requirements.md` 并自我校验

若 spec.md 含 `[NEEDS CLARIFICATION]` 标记，speckit-specify 会自动提出问题并等待你的选择——回答即可，这不算额外 Gate，是规格自洁过程。

---

## Step 3：歧义消除 〔按需，无 Gate〕

**仅当 spec.md 仍有未解决的歧义时，调用 `speckit-clarify` skill。**

判断标准：spec.md 中是否还有 `[NEEDS CLARIFICATION]` 标记，或者功能边界描述存在互相矛盾之处。

无歧义则跳过此步，直接进入 Step 4。

---

## Step 4：技术方案 〔无 Gate〕

**调用 `speckit-plan` skill。**

基于 spec.md 生成 `plan.md`：技术选型、模块划分、接口设计、风险点。AI 自主生成，无 Gate。

**轻量 issue 的跳过条件：** 若功能改动局限于 1-2 个文件且逻辑简单，可跳过 speckit-plan，直接进入 Step 4.5（G_SPEC 仅评审 spec.md）。跳过时在对话中注明"因改动范围小跳过 plan"。

---

## Step 4.5：规格评审 〔G_SPEC HARD-GATE〕

对 spec.md（需求）和 plan.md（技术方案）进行联合评审，在进入实现前确认两者均无重大问题。

**AI 自动输出评审结论，格式如下：**

```
⏸ G_SPEC Gate：规格评审

### 需求评审（spec.md）
- [ ] 所有 FR 可测试、无歧义
- [ ] 场景覆盖边界情况
- [ ] spec.md 与 design.md 目标一致，无矛盾
- [ ] 实现范围无隐性扩大

### 技术方案评审（plan.md）
- [ ] 技术选型可行，无明显遗漏依赖
- [ ] 主要风险已识别
- [ ] 接口/模块划分与需求对齐

**结论**：✅ 通过 / ❌ 有问题（列出具体条目）

---
👉 通过后进入任务拆解；有问题请说明修正方向。
```

G_SPEC Gate 通过条件：用户明确说"同意"/"ok"/"继续"。

**若评审发现问题**：
- 需求问题 → 返回 Step 2/3 修正 spec.md，修正后重新执行 G_SPEC 评审
- 技术方案问题 → 返回 Step 4 修正 plan.md，修正后重新执行 G_SPEC 评审

**轻量 issue 的跳过条件：** 若 Step 4 已跳过 speckit-plan（改动范围极小），G_SPEC 仅评审 spec.md 需求部分，plan.md 评审项略过。

---

## Step 5：任务拆解 〔无 Gate〕

**调用 `speckit-tasks` skill。**

基于 spec.md 和 plan.md（若存在）生成 `tasks.md`：按依赖顺序排列的可执行任务清单，每条任务有明确的完成标准。

---

## Step 6：实现 〔无 Gate，AI 连续执行〕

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

---

## Step 7：specs 收口 〔G2 Gate〕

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
⏸ G2 Gate：specs 收口

{上面生成的 diff，或"无 specs 变更：{原因}"}

---
👉 确认后我会：将 diff 写入 specs/product.md 和/或 specs/tech.md，并将 diff 存档到 specs/<NNN>/spec-merge/specs-diff.md

确认通过请回复「同意」，需要修改请说明。
```

**G2 Gate 不可跳过。** 无 specs 变更时也必须走 Gate 确认结论。

### 7.5 落盘

用户确认后：
1. 将新版内容写入 `specs/product.md` 和/或 `specs/tech.md`
2. 将确认后的 diff 原文（含来源产物和冲突检查记录）写入 `specs/<NNN>-<feature-name>/spec-merge/specs-diff.md`
3. 输出完成摘要：更新了哪些 H2 章节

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
