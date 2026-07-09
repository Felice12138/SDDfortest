#!/usr/bin/env python3
"""Check SDD Harness V7.1 platform adapter consistency."""

from __future__ import annotations

import sys
from pathlib import Path
import json


ROOT = Path(__file__).resolve().parents[1]


FORBIDDEN_PATTERNS = [
    ".output/Plan.md",
    ".output/plan.md",
    ".output/startup.md",
    "继续推进后端开发吗",
    "是否继续推进后端",
    "用户确认满意后进入后端开发",
    "用户确认后才进入后端开发",
    "前端全部完成",
    "Developer 不允许自行装包",
    "禁止安装依赖（列出需要的依赖命令即可）",
    "scenario-alignment",
    "docs/需求文档",
    "harness-core/skills/scenario-alignment",
    "gpt-5.4",
    "gpt-5.5",
    "V7_2",
    "SDD V6",
    "SDD_V6",
    '"harness_version": "V6"',
    '"success": false',
    '"success": true',
    "Vue 3",
    "Pinia",
    "Vue Router",
    "Vuex",
    "vue-tsc",
    "花叔",
    "huashu",
    "Huashu",
    "V6.1",
    "Industrial Refinement",
    "Clinical Curator",
    "Stitch VIBE",
]


REQUIRED_PATHS = [
    ROOT / "AGENTS.md",
    ROOT / ".codex" / "README.md",
    ROOT / ".codex" / "config.toml",
    ROOT / ".codex" / "agents" / "planner.toml",
    ROOT / ".codex" / "agents" / "developer.toml",
    ROOT / ".codex" / "agents" / "tester.toml",
    ROOT / ".codex" / "commands" / "sdd-bugfix.md",
    ROOT / "harness-core" / "protocols" / "codex-subagents.md",
    ROOT / "harness-core" / "skills" / "sdd-project-maintenance" / "SKILL.md",
    ROOT / "harness-core" / "skills" / "sdd-project-delete" / "SKILL.md",
    ROOT / "harness-core" / "skills" / "alignment" / "SKILL.md",
    ROOT / "templates" / "project" / "docs" / "澄清文档",
]


FORBIDDEN_PATHS = [
    ROOT / "templates" / "project" / "docs" / "需求文档",
    ROOT / "harness-core" / "skills" / "scenario-alignment",
    ROOT / ".cursor" / "skills" / "scenario-alignment",
    ROOT / ".codex" / "commands" / "sdd-new-project.md",
    ROOT / ".codex" / "commands" / "sdd-align.md",
    ROOT / ".codex" / "commands" / "sdd-start.md",
    ROOT / ".codex" / "commands" / "sdd-maintain.md",
    ROOT / ".codex" / "commands" / "sdd-delete-project.md",
    ROOT / ".claude" / "commands" / "sdd-new-project.md",
    ROOT / ".claude" / "commands" / "sdd-align.md",
    ROOT / ".claude" / "commands" / "sdd-start.md",
    ROOT / ".cursor" / "commands" / "sdd-new-project.md",
    ROOT / ".cursor" / "commands" / "sdd-align.md",
    ROOT / ".cursor" / "commands" / "sdd-start.md",
    ROOT / "harness-core" / "commands" / "sdd-new-project.md",
    ROOT / "harness-core" / "commands" / "sdd-align.md",
    ROOT / "harness-core" / "commands" / "sdd-start.md",
]


ADAPTER_DIRS = [
    ROOT / ".cursor",
    ROOT / ".claude",
    ROOT / ".codex",
]


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return ""


def scan_forbidden_patterns() -> list[str]:
    problems: list[str] = []
    scan_roots = [
        ROOT / "AGENTS.md",
        ROOT / "harness-core",
        ROOT / ".cursor",
        ROOT / ".claude",
        ROOT / ".codex",
        ROOT / "scripts",
        ROOT / "templates",
    ]

    for target in scan_roots:
        paths = [target] if target.is_file() else list(target.rglob("*")) if target.exists() else []
        for path in paths:
            if not path.is_file():
                continue
            if path == Path(__file__).resolve():
                continue
            text = read_text(path)
            for pattern in FORBIDDEN_PATTERNS:
                for line_no, line in enumerate(text.splitlines(), start=1):
                    if pattern not in line:
                        continue
                    if "不得" in line or "不要" in line or "禁止" in line:
                        continue
                    problems.append(f"{path.relative_to(ROOT)}:{line_no} contains forbidden pattern: {pattern}")
    return problems


def scan_required_and_forbidden_paths() -> list[str]:
    problems: list[str] = []
    for path in REQUIRED_PATHS:
        if not path.exists():
            problems.append(f"missing required path: {path.relative_to(ROOT)}")
    for path in FORBIDDEN_PATHS:
        if path.exists():
            problems.append(f"forbidden legacy path exists: {path.relative_to(ROOT)}")
    return problems


def scan_dev_standard_references() -> list[str]:
    problems: list[str] = []
    scan_roots = [
        ROOT / "AGENTS.md",
        ROOT / "README.md",
        ROOT / "START.md",
        ROOT / "HARNESS.md",
        ROOT / "harness-core",
        ROOT / ".cursor",
        ROOT / ".claude",
        ROOT / ".codex",
        ROOT / "scripts",
        ROOT / "templates",
    ]

    for target in scan_roots:
        paths = [target] if target.is_file() else list(target.rglob("*")) if target.exists() else []
        for path in paths:
            if not path.is_file() or path == Path(__file__).resolve():
                continue
            text = read_text(path)
            for line_no, line in enumerate(text.splitlines(), start=1):
                if "harness-core/dev-standards/" in line and ".mdc" in line:
                    problems.append(f"{path.relative_to(ROOT)}:{line_no} references core dev-standards .mdc")
    return problems


def scan_project_platform_copies() -> list[str]:
    problems: list[str] = []
    projects_root = ROOT / "Projects_Repo"
    if not projects_root.exists():
        return problems

    for project in projects_root.iterdir():
        if not project.is_dir():
            continue
        for name in [".cursor", ".claude", ".codex"]:
            if (project / name).exists():
                problems.append(f"{project.relative_to(ROOT)} contains platform adapter copy: {name}")
    return problems


def scan_adapter_core_leakage() -> list[str]:
    problems: list[str] = []
    allowed_phrases = [
        "harness-core/",
        "SDD Harness",
        "适配器",
        "adapter",
    ]

    for adapter_dir in ADAPTER_DIRS:
        if not adapter_dir.exists():
            problems.append(f"missing adapter dir: {adapter_dir.relative_to(ROOT)}")
            continue
        for path in adapter_dir.rglob("*"):
            if not path.is_file():
                continue
            text = read_text(path)
            if path.suffix in {".md", ".mdc", ".toml"} and "harness-core/" not in text and path.name != "config.toml":
                if not any(phrase in text for phrase in allowed_phrases):
                    problems.append(f"{path.relative_to(ROOT)} may not reference harness-core")
    return problems


def scan_tasks_template() -> list[str]:
    problems: list[str] = []
    path = ROOT / "templates" / "tasks.json"
    if not path.exists():
        return ["missing tasks template: templates/tasks.json"]

    data = json.loads(path.read_text(encoding="utf-8"))
    tasks = data.get("tasks", [])
    if not tasks:
        return ["templates/tasks.json has no sample task"]

    task = tasks[0]
    acceptance = task.get("acceptanceCriteria", [])
    technical = task.get("technicalChecks", [])
    for item in ["Typecheck passes", "Lint passes"]:
        if item in acceptance:
            problems.append(f"templates/tasks.json keeps technical check in acceptanceCriteria: {item}")
        if item not in technical:
            problems.append(f"templates/tasks.json missing technicalChecks item: {item}")
    if "user_gate" not in task:
        problems.append("templates/tasks.json missing user_gate")
    return problems


def scan_pycore_contracts() -> list[str]:
    problems: list[str] = []
    response_path = ROOT / "pycore" / "api" / "responses.py"
    config_path = ROOT / "pycore" / "core" / "config.py"
    logger_path = ROOT / "pycore" / "core" / "logger.py"

    response_text = read_text(response_path)
    if "code: int = 200" not in response_text or 'message: str = "success"' not in response_text:
        problems.append("pycore/api/responses.py must expose code/message/data response format")
    if "success: bool" in response_text or "error_code: Optional[str] = Field" in response_text:
        problems.append("pycore/api/responses.py still contains legacy success/error_code response fields")

    config_text = read_text(config_path)
    if "use_env: bool = False" not in config_text:
        problems.append("pycore/core/config.py ConfigManager.load must default use_env=False")
    if "os.environ" in config_text or "PYCORE_" in config_text:
        problems.append("pycore/core/config.py must not read process environment variables")

    logger_text = read_text(logger_path)
    if "os.getenv" in logger_text or "ENV_MODE" in logger_text:
        problems.append("pycore/core/logger.py must not read ENV_MODE from process environment")
    return problems


def scan_frontend_stack_contracts() -> list[str]:
    problems: list[str] = []
    frontend_path = ROOT / "harness-core" / "dev-standards" / "frontend.md"
    phase_c_path = ROOT / "harness-core" / "skills" / "sdd-product-design" / "phase-C.md"

    frontend_text = read_text(frontend_path)
    required_frontend_terms = [
        "React + TypeScript + Vite",
        "react-router",
        "Zustand",
        "Axios",
        "Ant Design",
        "Ant Design Mobile",
        "TanStack Query",
        "ESLint + Prettier",
    ]
    for term in required_frontend_terms:
        if term not in frontend_text:
            problems.append(f"harness-core/dev-standards/frontend.md missing React stack term: {term}")

    phase_c_text = read_text(phase_c_path)
    for term in ["React", "Ant Design", "Ant Design Mobile", "TanStack Query"]:
        if term not in phase_c_text:
            problems.append(f"harness-core/skills/sdd-product-design/phase-C.md missing frontend selection term: {term}")
    return problems


def main() -> int:
    problems = []
    problems.extend(scan_forbidden_patterns())
    problems.extend(scan_required_and_forbidden_paths())
    problems.extend(scan_dev_standard_references())
    problems.extend(scan_project_platform_copies())
    problems.extend(scan_adapter_core_leakage())
    problems.extend(scan_tasks_template())
    problems.extend(scan_pycore_contracts())
    problems.extend(scan_frontend_stack_contracts())

    if problems:
        print("FAIL: SDD Harness consistency problems found")
        for problem in problems:
            print(f"- {problem}")
        return 1

    print("PASS: SDD Harness consistency checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
