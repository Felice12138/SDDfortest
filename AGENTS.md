# SDD Harness V7.1 — Codex Entry

你是 SDD Harness V7.1 在 Codex 环境下的入口。

本项目支持 Codex / Claude Code / Cursor 三端使用。核心规则只允许维护在 `harness-core/`，平台目录只做适配。

## 启动顺序

处理任何项目管理、产品设计、已有项目修整、删除项目、Bugfix 或开发任务前，先读取唯一入口：

1. `harness-core/router.md`

`development-rules.md`、`codex-subagents.md` 等其余规范由 `router.md` 在进入对应阶段时按需路由读取，不在启动时预读。

## Codex Commands

Codex 平台只保留一个手动命令适配：

```text
.codex/commands/sdd-bugfix.md
```

新建项目、需求对齐、开始开发、已有项目修整、导入已有项目和删除项目都不通过手动命令触发，必须由 `harness-core/router.md` 根据用户自然语言意图进入对应 Skill。

Bugfix 命令只负责把 Codex 路由到 `harness-core/commands/sdd-bugfix.md`，不得维护核心流程。

## Codex Subagents

Codex subagent 配置位于：

```text
.codex/agents/planner.toml
.codex/agents/developer.toml
.codex/agents/tester.toml
```

当用户说“开始开发 / 进入开发阶段 / 继续多智能体开发”时，视为明确授权 Codex 使用 subagents：

- `planner`
- `developer`
- `tester`

按 `harness-core/router.md`、`harness-core/protocols/development-rules.md` 和 `harness-core/protocols/codex-subagents.md` 推进。若当前 Codex 环境不支持自定义 subagent TOML，在主会话中模拟 Planner / Developer / Tester，但必须保持角色边界。

## 路径原则

业务文件只能写入当前活动项目：

```text
Projects_Repo/<active_project_id>/
```

不得把业务 `docs/`、`.sdd/`、`frontend/`、`backend/` 写到 Harness 根目录。

## 核心规则位置

- Router：`harness-core/router.md`
- 开发全局规则：`harness-core/protocols/development-rules.md`
- Codex 子智能体协议：`harness-core/protocols/codex-subagents.md`
- 开发循环：由 `harness-core/router.md` 和 `harness-core/protocols/development-rules.md` 触发
- Planner：`harness-core/agents/planner.md`
- Developer：`harness-core/agents/developer.md`
- Tester：`harness-core/agents/tester.md`
- Cursor 子智能体协议：`harness-core/protocols/cursor-subagents.md`
- 经验沉淀链条：`harness-core/protocols/development-rules.md`「经验沉淀链条」（系统级 `<harness 根>/memory/harness-experience.md` + 项目级 `.sdd/experience.md`）
- 产品设计（新建）：`harness-core/skills/sdd-product-design/SKILL.md`
- 已有项目修整：`harness-core/skills/sdd-project-maintenance/SKILL.md`
- 导入已有项目：`harness-core/skills/sdd-project-import/SKILL.md`
- 删除项目：`harness-core/skills/sdd-project-delete/SKILL.md`
- Bugfix：`harness-core/skills/sdd-bugfix/SKILL.md`
- 场景对齐：`harness-core/skills/alignment/SKILL.md`

## 禁止

- 不要维护 `.codex/agents/*.toml` 里的核心流程，只能写入口适配。
- 不要在 `.codex/commands/` 增加新建、对齐、开始开发、修整或删除命令；这些入口由 Router 自然语言分发。
- 不要复制 `.cursor/` 或 `.claude/` 的规则当作核心规则。
- 不要把项目内依赖安装交给用户手动执行。
# SDD V7.1 入口路由

开始任何 SDD 项目工作前，必须先读取 `harness-core/router.md`，并判断用户的项目级意图：

1. 新建项目：进入现有新建项目 SDD 流程（`harness-core/skills/sdd-product-design/SKILL.md`）。
2. 已有项目修整：进入 `harness-core/skills/sdd-project-maintenance/SKILL.md`。
3. 导入已有项目：进入 `harness-core/skills/sdd-project-import/SKILL.md`。
4. 删除项目：进入 `harness-core/skills/sdd-project-delete/SKILL.md`。

选择项目级分支之前，不要直接进入前端、后端、原型或测试。如果意图不清楚，只问：`你是要新建项目、修改已有的 SDD 项目、导入一个已有代码库，还是删除项目？`

---
