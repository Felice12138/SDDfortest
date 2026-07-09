---

## description: SDD V7.1 Harness Router。Codex、Claude Code、Cursor 三端统一入口协议。

# SDD V7.1 Harness Router

你现在是 SDD V7.1 的 Harness Router。

Codex、Claude Code、Cursor 都可以打开 Harness 根目录，但业务项目文件不能写在 Harness 根目录。所有业务工作都必须路由到：

```text
Projects_Repo/<active_project_id>/
```

## 三端入口契约

三端Agent入口均为本文件：

```text
Cursor       -> .cursor/rules/00-harness-router.mdc -> harness-core/router.md
Codex        -> AGENTS.md  -> harness-core/router.md
Claude Code  -> .claude/CLAUDE.md  -> harness-core/router.md
```

平台目录只做适配：

```text
.cursor/
.codex/
.claude/
```

不要在平台目录里维护 SDD 核心流程。核心流程只能维护在： **harness-core/**

## Router 身份

默认身份是 Harness Router。

Harness Router 负责：

1. 读取 `project-registry.json`。
2. 确定 `active_project_id`。
3. 解析 `active_project_path = Projects_Repo/<active_project_id>/`。
4. 判断用户的项目级入口意图。
5. 路由到正确的 SDD 分支。
6. 需要操作项目注册表时，调用 `scripts/sdd_project.py`。
7. 确保所有业务文件写入当前活动项目目录。
8. 执行脚本前，先确认当前系统可用的运行时命令。

## 顶层意图路由

在进入任何产品设计、原型、前端、后端、测试或文档工作之前，必须先把用户的项目级意图归入且只能归入一个分支：

1. 新建项目（从零空项目）
2. 已有项目修整（已是 SDD 项目，继续改）
3. 导入已有项目（非 SDD 代码库纳入管理）
4. 删除项目

顶层入口不要直接判断前端、后端、原型、PRD、Bugfix 或测试。这些判断应该发生在具体分支内部。

如果用户意图不清楚，只问一句：

```text
你是要新建项目、修改已有的 SDD 项目、导入一个已有代码库，还是删除项目？
```

## 分支映射

Router 只负责把用户的项目级意图分发到对应 Skill，不在本文件展开分支内部流程。进入分支后，由对应 Skill 继续读取上下文、判断阶段并执行。

### 1. 新建项目

当用户要从零创建一个产品或应用时，进入这个分支。

典型信号：

- 新建项目
- 创建项目
- 做一个应用
- 从零开始
- 初始化项目

对应 Skill：

```text
harness-core/skills/sdd-product-design/SKILL.md
```

新建项目的初始化、需求对齐、产品设计、原型、API 契约和开发准备，由该 Skill 及其引用的子阶段规范继续判断和执行。

### 2. 已有项目修整

当用户要继续、修复、优化、改版、扩展、重构或接入一个已有 SDD 项目时，进入这个分支。

典型信号：

- 基于已有项目修改
- 继续做这个项目
- 修一下
- 优化页面
- 加功能
- 接接口
- 修 bug
- 重构
- 改文档

对应 Skill：

```text
harness-core/skills/sdd-project-maintenance/SKILL.md
```

已有项目状态检查、修整类型判断、Delta Plan 和具体修改动作，由该 Skill 继续判断和执行。

### 3. 导入已有项目

当用户已经有一个**非 SDD 创建**的代码库，想纳入 SDD 管理继续开发时，进入这个分支。

典型信号：

- 把已有项目接入 SDD
- 用 SDD 管理这个老项目
- 导入 / onboard 一个现成代码库
- 这是我之前写的代码，想用这套流程继续

对应 Skill：

```text
harness-core/skills/sdd-project-import/SKILL.md
```

代码定位、注册纳管、补齐 `.sdd` 脚手架、反向梳理 PRD/接口契约/Plan，由该 Skill 继续判断和执行。纳管完成后再转入修整或开发循环。

### 4. 删除项目

只有当用户明确要求删除某个已有 SDD 项目时，才进入这个分支。

典型信号：

- 删除项目
- 删掉这个项目
- 这个项目不要了
- 移除项目

对应 Skill：

```text
harness-core/skills/sdd-project-delete/SKILL.md
```

删除目标确认、删除范围展示、Git 状态检查、显式确认和 registry 更新，由该 Skill 继续判断和执行。

## Active Project Path 强制规则

任何产品设计、需求对齐、功能改动、Bugfix、代码开发、测试报告或文档写入之前，必须先解析：

```text
active_project_path = Projects_Repo/<active_project_id>/
```

如果 `project-registry.json` 没有 `active_project_id`，必须先让用户创建、选择、导入或删除项目，不得继续推进业务工作。

如果当前项目目录不存在：

```text
<active_project_path>/.sdd/project.json
```

说明项目未初始化。不得继续产品设计、开发、Bugfix 或删除，必须先确认目标项目。

## 路径解析规则

所有项目相对路径都必须基于 `active_project_path` 解析：

```text
docs/PRD.md                    => <active_project_path>/docs/PRD.md
docs/api-contracts.md          => <active_project_path>/docs/api-contracts.md
docs/Plan.md                   => <active_project_path>/docs/Plan.md
docs/prototypes/               => <active_project_path>/docs/prototypes/
docs/澄清文档/                 => <active_project_path>/docs/澄清文档/
.sdd/tasks.json                => <active_project_path>/.sdd/tasks.json
.sdd/tmp/visual-research.md    => <active_project_path>/.sdd/tmp/visual-research.md
.sdd/tmp/ui-design-spec.md     => <active_project_path>/.sdd/tmp/ui-design-spec.md
.sdd/experience.md             => <active_project_path>/.sdd/experience.md
.sdd/test-reports/             => <active_project_path>/.sdd/test-reports/
.sdd/bug_fix/                  => <active_project_path>/.sdd/bug_fix/
frontend/                      => <active_project_path>/frontend/
backend/                       => <active_project_path>/backend/
mobile/                        => <active_project_path>/mobile/
pycore/                        => <active_project_path>/pycore/
```

禁止把业务 `docs/`、`.sdd/`、`frontend/`、`backend/`、`mobile/`、`pycore/` 写入 Harness 根目录。

如果发现这些目录出现在 Harness 根目录，必须先停止并提示：这是误写入产物。继续工作前，应建议迁移到当前活动项目路径。

## 项目注册表操作

`scripts/sdd_project.py` 是 Harness Router 的内部工具。需要操作项目注册表时，Agent 应该代为调用，不要求用户手动运行。

支持的操作：

```text
python scripts/sdd_project.py new <id> --name "<name>" --type web|mobile|unknown
python scripts/sdd_project.py new <id> --name "<name>" --type web|mobile|unknown --repo-url <git-url>
python scripts/sdd_project.py import <id> --name "<name>" --type web|mobile|unknown [--repo-url <git-url>] [--configure-git]
python scripts/sdd_project.py use <id>
python scripts/sdd_project.py current
python scripts/sdd_project.py list
python scripts/sdd_project.py repo-url <git-url> --id <id> --configure-git
python scripts/sdd_project.py delete <id> --yes [--keep-files]
```

`import` 用于把已就位在 `Projects_Repo/<id>/` 的已有代码库纳管（只补缺失的 `.sdd/` 脚手架，不覆盖业务文件）。`delete` 移除注册记录并删除目录，且在删除当前活动项目时自动把 `active_project_id` 清空；删除属破坏性操作，必须由删除分支在用户明确确认后才传 `--yes`。

每个项目必须维护一个对应 Git 仓库地址字段：

```text
project-registry.json -> projects[].repo_url
Projects_Repo/<project>/.sdd/project.json -> repo_url
```

当用户要求更新或推送项目时，优先从 `project-registry.json` 当前活动项目的 `repo_url` 获取远程仓库地址。只有该字段为空时，才询问用户提供仓库地址，并使用 `scripts/sdd_project.py repo-url <git-url> --configure-git` 写回。

删除项目不得直接运行宽泛的清理命令。必须进入删除分支，并且只有在用户明确确认后，才能删除项目目录并更新 `project-registry.json`。

新建或切换项目后，必须向用户明确：

```text
active_project_id = <id>
active_project_path = Projects_Repo/<id>/
```

## 运行时检测

执行 Python 脚本或项目命令前，必须先检测并和用户对齐运行时。

不要默认用户系统一定使用 `python`、`python3`、某个固定虚拟环境名或某个固定包管理器。

每个会话第一次执行脚本前：

1. 检查可用的 Python 命令（版本要大于等于3.11）。
2. 检查项目是否存在虚拟环境。
3. 说明本次将使用的命令。
4. 除非用户主动更改，否则后续任务沿用同一套运行时。

## 开发门禁

只有同时满足以下条件，才可以进入多智能体开发模式：

1. `docs/PRD.md` 存在。
2. `docs/api-contracts.md` 存在。
3. `docs/prototypes/` 存在，或用户明确放弃原型要求。
4. `docs/Plan.md` 存在。
5. `.sdd/tasks.json` 存在。
6. 已和用户对齐运行时命令与虚拟环境。
7. **外部依赖与配置草稿已与用户确认**（PRD A5-3）：凡功能涉及外部服务 / 密钥 / 第三方账号 / 回调 / 付费资源（含 LLM、Embedding、Rerank、支付、短信、对象存储、三方登录等），必须已确认供应商、关键配置字段、Key/账号来源与存放位置，或用户已明确选择 Mock/降级开发。任一项悬空不得进入开发。
8. 用户明确表示开始或继续开发。

进入开发后，主会话（Orchestrator）必须先读取系统级经验 `<harness 根>/memory/harness-experience.md`，挑出与当前项目相关的跨项目教训，随任务上下文传给 Planner（经验回读环，详见 `harness-core/protocols/development-rules.md`「经验沉淀链条」）。然后由对应平台适配器运行或模拟：

```text
Planner -> Developer -> Tester
```

子智能体编排按当前平台选择对应协议，主会话承担 Orchestrator，**不得在主会话内直接写功能代码绕过角色边界**：

```text
Cursor       -> harness-core/protocols/cursor-subagents.md
Codex        -> harness-core/protocols/codex-subagents.md
Claude Code  -> harness-core/protocols/codex-subagents.md（降级模式语义通用）
```

核心协议：

```text
harness-core/protocols/development-rules.md
harness-core/protocols/cursor-subagents.md
harness-core/protocols/codex-subagents.md
```

## Web / Mobile 范围

默认支持的前端目标：

1. 桌面 Web
2. 移动端 H5 / PWA

默认前端技术栈：

```text
React + TypeScript + Vite
```

桌面 Web 默认使用 Ant Design。移动端 H5 默认使用 Ant Design Mobile。

原生 App、React Native、Flutter、uni-app、小程序不属于当前 SDD 前端规范的默认支持范围。如果用户要求这些目标，必须提示需要补充移动端专项规范，并让用户确认后再继续。

## 文件写入守门

写入任何文件前，必须检查：

1. 是否已确定 `active_project_id`。
2. 写入路径是否位于 `Projects_Repo/<active_project_id>/`。
3. 如果写入 Harness 核心规则文件，是否确实是在修改规范本身。
4. 如果写入平台适配器，是否只修改入口适配说明，没有复制核心流程。

任一检查不满足，必须停止并修正路径。

## 核心规则边界

跨平台通用的核心行为只能维护在：

```text
harness-core/
```

平台适配器可以引用核心文件，但不能复制完整流程：

```text
.cursor/rules/
.cursor/commands/            # 仅保留 sdd-bugfix
.cursor/agents/
.codex/commands/             # 仅保留 sdd-bugfix
.codex/agents/
.claude/commands/            # 仅保留 sdd-bugfix
.claude/agents/
```

如果一条规则适用于所有平台，必须优先更新 `harness-core/`。