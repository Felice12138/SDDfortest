---
name: sdd-project-maintenance
description: SDD 已有项目修整流程。用于已有 SDD 项目的加功能、改版、改接口、重构、修文档、继续中断的项目；读取现有状态与经验，产出聚焦 Delta Plan，只改受影响文件，必要时转多智能体开发循环，收尾回写经验。
---

# SDD 已有项目修整 Skill V7.1

## 目标

当用户要修改一个已有 SDD 项目时，使用本 Skill。

目标不是重新启动完整新建流程，而是读取现有项目状态，理解用户要改什么，产出聚焦的 Delta Plan，然后只修改受影响文件。

## 何时使用

以下情况进入已有项目修整分支：

- UI 改版或页面优化
- 增加功能
- 修改已有功能
- 修复 Bug
- 接入或调整 API
- 重做原型或 Design Spec
- 重构实现
- 更新文档或验收标准
- 继续一个中断的 SDD 项目

## 必要输入

修改文件前，必须确认：

1. 目标项目名或路径
2. 用户希望修改什么
3. 当前项目阶段，如果能读取到
4. 用户期望改的是原型、前端、后端、测试还是文档

如果目标项目不明确，先询问项目名或路径。

## 状态检查

做决策前先读取现有项目：

1. `project-registry.json`
2. `Projects_Repo/<project>/.sdd/`
3. `Projects_Repo/<project>/docs/PRD.md`
4. `Projects_Repo/<project>/docs/Plan.md`
5. `Projects_Repo/<project>/docs/api-contracts.md`
6. `Projects_Repo/<project>/docs/prototypes/`
7. `Projects_Repo/<project>/frontend/`
8. `Projects_Repo/<project>/backend/` 或 `pycore/`
9. `Projects_Repo/<project>/.sdd/tasks.json`

只读取本次修改需要的文件，不做大范围重写。

## 经验回查（改动前必做）

动手改任何代码前，先查经验，避免重复踩坑（与 Bugfix「先查经验」一致）：

1. 读取项目级 `Projects_Repo/<project>/.sdd/experience.md`，检索与本次修整相关的历史坑与避坑规则。
2. 读取系统级 `<harness 根>/memory/harness-experience.md`，确认是否有跨项目通用教训适用于本次修整（如 Vite 代理、Mock 切真实、pycore 合规、固定高度容器缓冲等）。
3. 如果命中相关经验，必须在 Delta Plan 中明确「本次如何应用该经验/避免重犯」。

## 修整分支

### UI / 原型修改

用户要求改视觉风格、布局、页面结构、交互或原型时，进入此分支。

步骤：

1. 读取 `docs/prototypes/`，如存在则读取 `.sdd/tmp/visual-research.md`。
2. 只为相关功能读取 `docs/PRD.md` 和 `docs/Plan.md`。
3. 必要时更新 Design Spec 或原型。
4. 如果已有生产前端，必须保持原型和生产代码的边界。
5. 尽可能用浏览器或 Playwright 做视觉验证。

### 前端功能修改

用户要求改页面行为、状态、路由、组件或 mock 数据时，进入此分支。

步骤：

1. 读取前端技术栈和 scripts。
2. 读取受影响的页面、组件、store、service、types。
3. 生产前端默认保持 React + TypeScript + Vite。
4. 后端契约未就绪时，先用 mock 数据闭环。
5. 可用时运行 type-check、lint、build。

### API / 后端修改

用户要求新增或调整数据契约、接口、服务或后端逻辑时，进入此分支。

步骤：

1. 读取 `docs/api-contracts.md`。
2. 读取受影响的后端 routes、services、models。
3. PyCore 响应格式保持 `code`、`message`、`data`。
4. 如果契约变化，同步更新前端 service 和 types。
5. 可用时运行后端测试或 smoke check。

### Bugfix

用户报告行为异常、测试失败、运行时报错或 UI 问题时，进入此分支。

步骤：

1. 复现或检查失败现象。
2. 定位最小影响范围。
3. 修原因，不只修表象。
4. 运行最窄但有效的验证。
5. 汇报修了什么、验证了什么。

### 文档 / Plan 修改

用户要求调整 PRD、Plan、tasks、验收标准或课程框架表述时，进入此分支。

步骤：

1. 读取当前文档。
2. 只更新用户要求的章节。
3. 版本命名统一为 V7.1。
4. technical checks 和 acceptance criteria 必须分开。

## Delta Plan

较大修改前，先产出短 Delta Plan：

```text
修整目标：
影响范围：
要读的文件：
要改的文件：
验证方式：
```

非常小的修复可以用一句话说明 Delta Plan。

## 小改 vs 大改：是否转开发循环

根据 Delta Plan 的影响范围选择执行方式：

- **小改（直接执行）**：单点 UI/文案/样式、单个 Bug、单个接口字段、文档调整等。由本 Skill 直接读受影响文件并改，跑最窄验证即可，不进多智能体循环。
- **大改（转开发循环）**：新增完整功能、跨多页面/多接口改版、引入新外部服务、需要前后端联调的能力。必须先把改动落成增量任务，再走多智能体开发：
  1. 把 Delta Plan 增量同步进 `docs/PRD.md` / `docs/api-contracts.md` / `docs/Plan.md`（只增量，不重跑完整新建流程）。
  2. 如涉及新外部依赖，更新 PRD「A5-3 外部依赖与配置草稿」并与用户确认（接 router 开发门禁第 7 条）。
  3. 由 Planner 把增量写成 `.sdd/tasks.json` 新任务，按 `harness-core/protocols/development-rules.md` 与平台子智能体协议跑 Planner → Developer → Tester。
  4. 满足 router「开发门禁」后才进入开发循环；不得在主会话直接堆功能代码绕过角色边界。

## 收尾：回写经验（必做）

修整完成后：

1. 把本次踩到的坑、修复要点、后续避坑写入项目 `.sdd/experience.md`。
2. 如果是**跨项目通用**的新教训（不只本项目），在 `.sdd/experience.md` 标注 `[SYSTEM] 建议回传系统级经验`，由 Orchestrator 回传 `<harness 根>/memory/harness-experience.md`（与 Developer/Tester 的系统级经验回传链一致）。

## 约束

- 用户要求修改已有项目时，不能创建新项目。
- 除非产品目标变化，否则不要重新跑完整需求澄清。
- 不覆盖用户已有改动。
- 未进入删除项目分支并获得确认前，不能删除项目文件。
- 聚焦修整任务时，不改无关文件。
