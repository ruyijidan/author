# Skills Index

> 这是由 `scripts/generate_skill_docs.py` 自动生成的目录页。

这是一份给人看的 `author` skills 导航页。

如果你第一次接触这个仓库，可以把它理解成一张流程地图：

- 从哪里开始
- 每一步大概做什么
- 卡住时该看哪个 skill
- 现在主链会用什么格式提示你当前阶段和下一步

## 从哪里开始

- [`dev-flow`](./dev-flow.md)

如果你还没看过首次使用说明，建议先读：

- [Quickstart](../quickstart.md)

## 按流程看 skills

### 入口与总编排

从哪里开始，以及如何把一次需求推进完整流程。

- [`dev-flow`](./dev-flow.md)  
  AI 辅助开发全流程编排。整合 brainstorming（方向）→ Spec Kit（规划）→ 规格评审→ subagent-driven-development（执行）→ spec-merge（知识沉淀）。人工 Gate 共 3-4 个。
- [`spec-phase`](./spec-phase.md)  
  只跑前半流程：初始化上下文 → constitution → spec → clarify → plan → G_SPEC，之后停止，不进入 tasks 或实现。

### 方向与需求阶段

把方向、范围和需求先讲清楚，再进入实现。

- [`brainstorming`](./brainstorming.md)  
  You MUST use this before any creative work - creating features, building components, adding functionality, or modifying behavior. Explores user intent, requirements and design before implementation.
- [`speckit-clarify`](./speckit-clarify.md)  
  Identify underspecified areas in the current feature spec by asking up to 5 highly targeted clarification questions and encoding answers back into the spec.
- [`speckit-specify`](./speckit-specify.md)  
  Create or update the feature specification from a natural language feature description.

### 方案与任务阶段

把需求转成技术方案和可执行任务。

- [`speckit-plan`](./speckit-plan.md)  
  Execute the implementation planning workflow using the plan template to generate design artifacts.
- [`speckit-tasks`](./speckit-tasks.md)  
  Generate an actionable, dependency-ordered tasks.md for the feature based on available design artifacts.
- [`writing-plans`](./writing-plans.md)  
  Use when you have a spec or requirements for a multi-step task, before touching code

### 实现与执行阶段

让 agent 稳定推进实现，必要时并行协作。

- [`dispatching-parallel-agents`](./dispatching-parallel-agents.md)  
  Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies
- [`subagent-driven-development`](./subagent-driven-development.md)  
  Use when executing implementation plans with independent tasks in the current session
- [`using-superpowers`](./using-superpowers.md)  
  Use when starting any conversation - establishes how to find and use skills, requiring Skill tool invocation before ANY response including clarifying questions

### 质量、验证与调试

在写代码、调试和声称完成前，加上纪律和证据。

- [`receiving-code-review`](./receiving-code-review.md)  
  Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requires technical rigor and verification, not performative agreement or blind implementation
- [`requesting-code-review`](./requesting-code-review.md)  
  Use when completing tasks, implementing major features, or before merging to verify work meets requirements
- [`systematic-debugging`](./systematic-debugging.md)  
  Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes
- [`test-driven-development`](./test-driven-development.md)  
  Use when implementing any feature or bugfix, before writing implementation code
- [`verification-before-completion`](./verification-before-completion.md)  
  Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any success claims; evidence before assertions always

### 收尾与协作支持

处理分支收尾、隔离开发和 skill 自身演进。

- [`finishing-a-development-branch`](./finishing-a-development-branch.md)  
  Use when implementation is complete, all tests pass, and you need to decide how to integrate the work - guides completion of development work by presenting structured options for merge, PR, or cleanup
- [`using-git-worktrees`](./using-git-worktrees.md)  
  Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated workspace exists via native tools or git worktree fallback
- [`writing-skills`](./writing-skills.md)  
  Use when creating new skills, editing existing skills, or verifying skills work before deployment

## 按常见问题找 skill

### 我有一个功能想法，但还没整理清楚

- [`dev-flow`](./dev-flow.md)
- [`spec-phase`](./spec-phase.md)
- [`brainstorming`](./brainstorming.md)

### 我只想先把宪章、spec、plan 和 G_SPEC 跑完，不进入实现

- [`spec-phase`](./spec-phase.md)

### 我已经知道要做什么，想把需求写清楚

- [`speckit-specify`](./speckit-specify.md)

### 我已经有需求，想把技术方案写清楚

- [`speckit-plan`](./speckit-plan.md)

### 我想在开工前检查需求是否明确、方案是否合理

- [`dev-flow`](./dev-flow.md)

### 我已经开始做实现，想让执行过程更稳

- [`subagent-driven-development`](./subagent-driven-development.md)
- [`test-driven-development`](./test-driven-development.md)
- [`verification-before-completion`](./verification-before-completion.md)

### 我遇到 bug 或测试失败，不想靠猜修

- [`systematic-debugging`](./systematic-debugging.md)

## 推荐阅读顺序

1. [Quickstart](../quickstart.md)
2. [`dev-flow`](./dev-flow.md)
3. [spec-template.md](../templates/spec-template.md)
4. [plan-template.md](../templates/plan-template.md)
5. [g-spec-review-template.md](../templates/g-spec-review-template.md)

## 当前状态说明

这份目录页由脚本生成，后续应尽量通过更新 `skills/*/SKILL.md` 来驱动这里的变化。
主链相关 skill 也在逐步统一阶段头、Gate 提示和交接摘要，减少流程推进时的迷失感。
