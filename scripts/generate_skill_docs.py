#!/usr/bin/env python3
"""Generate human-readable skill docs from skills/*/SKILL.md."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re


REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
DOCS_SKILLS_DIR = REPO_ROOT / "docs" / "skills"
INDEX_PATH = DOCS_SKILLS_DIR / "index.md"


CATEGORY_CONFIG = [
    (
        "入口与总编排",
        "从哪里开始，以及如何把一次需求推进完整流程。",
        {"dev-flow", "spec-phase"},
    ),
    (
        "方向与需求阶段",
        "把方向、范围和需求先讲清楚，再进入实现。",
        {"brainstorming", "speckit-specify", "speckit-clarify"},
    ),
    (
        "方案与任务阶段",
        "把需求转成技术方案和可执行任务。",
        {"speckit-plan", "speckit-tasks", "writing-plans"},
    ),
    (
        "实现与执行阶段",
        "让 agent 稳定推进实现，必要时并行协作。",
        {"subagent-driven-development", "dispatching-parallel-agents", "using-superpowers"},
    ),
    (
        "质量、验证与调试",
        "在写代码、调试和声称完成前，加上纪律和证据。",
        {
            "test-driven-development",
            "systematic-debugging",
            "verification-before-completion",
            "requesting-code-review",
            "receiving-code-review",
        },
    ),
    (
        "收尾与协作支持",
        "处理分支收尾、隔离开发和 skill 自身演进。",
        {"finishing-a-development-branch", "using-git-worktrees", "writing-skills"},
    ),
]

QUESTION_MAP = [
    (
        "我有一个功能想法，但还没整理清楚",
        ["dev-flow", "spec-phase", "brainstorming"],
    ),
    (
        "我只想先把宪章、spec、plan 和 G_SPEC 跑完，不进入实现",
        ["spec-phase"],
    ),
    (
        "我已经知道要做什么，想把需求写清楚",
        ["speckit-specify"],
    ),
    (
        "我已经有需求，想把技术方案写清楚",
        ["speckit-plan"],
    ),
    (
        "我想在开工前检查需求是否明确、方案是否合理",
        ["dev-flow"],
    ),
    (
        "我已经开始做实现，想让执行过程更稳",
        ["subagent-driven-development", "test-driven-development", "verification-before-completion"],
    ),
    (
        "我遇到 bug 或测试失败，不想靠猜修",
        ["systematic-debugging"],
    ),
]


@dataclass
class SkillDoc:
    slug: str
    name: str
    description: str
    title: str
    source_path: Path
    category: str
    category_summary: str
    has_gate: bool
    creates_artifacts: bool
    next_skills: list[str]
    output_paths: list[str]

    @property
    def page_path(self) -> Path:
        return DOCS_SKILLS_DIR / f"{self.slug}.md"


def parse_frontmatter_and_body(text: str) -> tuple[dict[str, str], str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            frontmatter_lines = lines[1:idx]
            body = "\n".join(lines[idx + 1 :])
            data: dict[str, str] = {}
            for line in frontmatter_lines:
                if ":" not in line:
                    continue
                key, value = line.split(":", 1)
                data[key.strip()] = value.strip().strip('"').strip("'")
            return data, body
    return {}, text


def find_first_heading(body: str) -> str:
    for line in body.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def infer_category(slug: str) -> tuple[str, str]:
    for category, summary, names in CATEGORY_CONFIG:
        if slug in names:
            return category, summary
    return "其他", "尚未分组的辅助 skill。"


def infer_next_skills(body: str) -> list[str]:
    found: list[str] = []
    pattern = re.compile(r"`([a-z0-9-]+)` skill|调用 `([a-z0-9-]+)`|invoke ([a-z0-9-]+)|invoke the ([a-z0-9-]+)", re.IGNORECASE)
    for match in pattern.finditer(body):
        for group in match.groups():
            if group and group not in found:
                found.append(group)
    return found[:5]


def infer_output_paths(body: str) -> list[str]:
    candidates: list[str] = []
    for match in re.finditer(r"`([^`\n]+/(?:[^`\n]+))`", body):
        value = match.group(1).strip()
        if "/" not in value:
            continue
        if value.startswith("./"):
            continue
        if value not in candidates:
            candidates.append(value)
    return candidates[:8]


def infer_has_gate(body: str) -> bool:
    upper_body = body.upper()
    return "HARD-GATE" in upper_body or "G_SPEC" in upper_body or "G1" in upper_body or "G2" in upper_body


def infer_creates_artifacts(output_paths: list[str]) -> bool:
    return any(path.startswith("specs/") or path.startswith("docs/") for path in output_paths)


def load_skills() -> list[SkillDoc]:
    skills: list[SkillDoc] = []
    for skill_file in sorted(SKILLS_DIR.glob("*/SKILL.md")):
        slug = skill_file.parent.name
        text = skill_file.read_text(encoding="utf-8")
        frontmatter, body = parse_frontmatter_and_body(text)
        name = frontmatter.get("name", slug)
        description = frontmatter.get("description", "").strip()
        title = find_first_heading(body) or name
        category, category_summary = infer_category(slug)
        output_paths = infer_output_paths(body)
        skills.append(
            SkillDoc(
                slug=slug,
                name=name,
                description=description,
                title=title,
                source_path=skill_file.relative_to(REPO_ROOT),
                category=category,
                category_summary=category_summary,
                has_gate=infer_has_gate(body),
                creates_artifacts=infer_creates_artifacts(output_paths),
                next_skills=infer_next_skills(body),
                output_paths=output_paths,
            )
        )
    return skills


def render_skill_page(skill: SkillDoc) -> str:
    gate_text = "有，阅读时要特别关注审批或停顿点。" if skill.has_gate else "没有明显的硬 Gate，通常可连续执行。"
    artifact_text = "会，文档中提到了可能写入的路径。" if skill.creates_artifacts else "未明显声明固定产物路径，更多是过程型 skill。"

    lines = [
        f"# {skill.slug}",
        "",
        "> 这是由 `scripts/generate_skill_docs.py` 自动生成的说明页。",
        "",
        "## 这个 skill 是做什么的",
        "",
        skill.description or "暂无描述。",
        "",
        "## 它在流程里的位置",
        "",
        f"- 分类：{skill.category}",
        f"- 说明：{skill.category_summary}",
        "",
        "## 你使用它时通常会看到什么",
        "",
        f"- 标题：`{skill.title}`",
        f"- 是否有 Gate：{gate_text}",
        f"- 是否可能产出文档：{artifact_text}",
        "",
        "## 可能涉及的输出路径",
        "",
    ]

    if skill.output_paths:
        lines.extend([f"- `{path}`" for path in skill.output_paths])
    else:
        lines.append("- 未从文档中识别到稳定的输出路径")

    lines.extend(
        [
            "",
            "## 可能的下一个 skill",
            "",
        ]
    )

    if skill.next_skills:
        lines.extend([f"- `{name}`" for name in skill.next_skills])
    else:
        lines.append("- 未从文档中识别到明确的下游 skill")

    lines.extend(
        [
            "",
            "## 源文件",
            "",
            f"- [`{skill.source_path}`]({REPO_ROOT / skill.source_path}:1)",
            "",
        ]
    )
    return "\n".join(lines)


def render_index(skills: list[SkillDoc]) -> str:
    skills_by_slug = {skill.slug: skill for skill in skills}
    lines = [
        "# Skills Index",
        "",
        "> 这是由 `scripts/generate_skill_docs.py` 自动生成的目录页。",
        "",
        "这是一份给人看的 `author` skills 导航页。",
        "",
        "如果你第一次接触这个仓库，可以把它理解成一张流程地图：",
        "",
        "- 从哪里开始",
        "- 每一步大概做什么",
        "- 卡住时该看哪个 skill",
        "- 现在主链会用什么格式提示你当前阶段和下一步",
        "",
        "## 从哪里开始",
        "",
        "- [`dev-flow`](./dev-flow.md)",
        "",
        "如果你还没看过首次使用说明，建议先读：",
        "",
        "- [Quickstart](../quickstart.md)",
        "",
        "## 按流程看 skills",
        "",
    ]

    for category, summary, names in CATEGORY_CONFIG:
        lines.extend([f"### {category}", "", summary, ""])
        for slug in sorted(names):
            skill = skills_by_slug.get(slug)
            if not skill:
                continue
            lines.append(f"- [`{slug}`](./{slug}.md)  ")
            lines.append(f"  {skill.description or '暂无描述。'}")
        lines.append("")

    lines.extend(["## 按常见问题找 skill", ""])
    for question, slugs in QUESTION_MAP:
        lines.append(f"### {question}")
        lines.append("")
        for slug in slugs:
            skill = skills_by_slug.get(slug)
            if not skill:
                continue
            lines.append(f"- [`{slug}`](./{slug}.md)")
        lines.append("")

    lines.extend(
        [
            "## 推荐阅读顺序",
            "",
            "1. [Quickstart](../quickstart.md)",
            "2. [`dev-flow`](./dev-flow.md)",
            "3. [spec-template.md](../templates/spec-template.md)",
            "4. [plan-template.md](../templates/plan-template.md)",
            "5. [g-spec-review-template.md](../templates/g-spec-review-template.md)",
            "",
            "## 当前状态说明",
            "",
            "这份目录页由脚本生成，后续应尽量通过更新 `skills/*/SKILL.md` 来驱动这里的变化。",
            "主链相关 skill 也在逐步统一阶段头、Gate 提示和交接摘要，减少流程推进时的迷失感。",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    skills = load_skills()
    DOCS_SKILLS_DIR.mkdir(parents=True, exist_ok=True)
    for skill in skills:
        skill.page_path.write_text(render_skill_page(skill), encoding="utf-8")
    INDEX_PATH.write_text(render_index(skills), encoding="utf-8")


if __name__ == "__main__":
    main()
