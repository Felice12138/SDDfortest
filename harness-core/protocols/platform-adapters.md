# Platform Adapters

SDD Harness V7.1 uses one core and three thin platform adapters.

## Core

The only source of truth is:

```text
harness-core/
```

Core files contain platform-neutral rules for routing, product design, development loop, agents, skills, and dev standards.

## Codex

Codex entry files:

```text
AGENTS.md
.codex/README.md
.codex/config.toml
.codex/agents/planner.toml
.codex/agents/developer.toml
.codex/agents/tester.toml
.codex/commands/sdd-bugfix.md
```

Codex subagents are configured as TOML files. Their `developer_instructions` must only point to `harness-core/agents/*.md`.
Codex 只保留 `sdd-bugfix` 命令适配。新建项目、需求对齐、开始开发、已有项目修整和删除项目由 `harness-core/router.md` 根据自然语言意图分发。

If a Codex runtime does not support custom subagent TOML, follow:

```text
harness-core/protocols/codex-subagents.md
```

## Claude Code

Claude Code entry files:

```text
.claude/CLAUDE.md
.claude/agents/*.md
.claude/commands/sdd-bugfix.md
```

Claude files are adapters. They must only point to `harness-core/`.

## Cursor

Cursor entry files:

```text
.cursor/rules/*.mdc
.cursor/agents/*.md
.cursor/commands/sdd-bugfix.md
.cursor/skills/**
.cursor/dev-standards/*.mdc
```

Cursor files are adapters. They must only point to `harness-core/`.

Cursor subagents are invoked via the Task tool, with `subagent_type` mapping to `.cursor/agents/*.md`. Their instructions must only point to `harness-core/agents/*.md`. The orchestration rules live in:

```text
harness-core/protocols/cursor-subagents.md
```

## Project Directories

Managed projects under `Projects_Repo/<project-id>/` must not contain copied platform adapters:

```text
Projects_Repo/<project-id>/.cursor/
Projects_Repo/<project-id>/.claude/
Projects_Repo/<project-id>/.codex/
```

Project-local state belongs in:

```text
.sdd/
docs/
frontend/
backend/
mobile/
```
