from __future__ import annotations

import argparse
import os
import sys
from dataclasses import dataclass
from pathlib import Path

from .agent import AgentDependencyError
from .cli import DEFAULT_MODEL, _resolve_path, find_project_root, load_dotenv_local
from .context_loader import SceneNotFoundError, load_skill_context, normalize_scene_number
from .orchestrator_agent import generate_orchestration_plan
from .orchestrator_prompts import build_orchestration_prompt

ORCHESTRATOR_SKILLS = ["ai-short-orchestrator"]


@dataclass(frozen=True)
class PipelineStage:
    key: str
    label: str
    path_template: str | None


PIPELINE_STAGES: tuple[PipelineStage, ...] = (
    PipelineStage("script", "剧本/场景", None),
    PipelineStage("revision", "剧本审校改稿", "docs/generated/scene-{scene}-revision-pack.md"),
    PipelineStage("retention", "留存策略", "outputs/retention/scene-{scene}-retention-report.md"),
    PipelineStage("director", "导演包", "outputs/scene-{scene}-director-pack.md"),
    PipelineStage("storyboard", "分镜视觉提示词", "outputs/storyboard/scene-{scene}-storyboard-pack.md"),
    PipelineStage("consistency", "角色/场景一致性", "outputs/consistency/scene-{scene}-consistency-pack.md"),
    PipelineStage("audio", "音乐/音效/唱腔", "outputs/audio/scene-{scene}-audio-pack.md"),
    PipelineStage("editing", "剪辑节奏", "outputs/editing/scene-{scene}-editing-pack.md"),
    PipelineStage("publishing", "发布包装", "outputs/publishing/scene-{scene}-publishing-pack.md"),
)


def default_orchestration_output_path(project_root: Path, scene: str | None) -> Path:
    if scene:
        filename = f"scene-{normalize_scene_number(scene)}-orchestration-plan.md"
    else:
        filename = "orchestration-plan.md"
    return project_root / "outputs" / "orchestration" / filename


def build_orchestration_request_text(
    prompt: str | None,
    prompt_file: Path | None,
    scene: str | None = None,
    platform: str | None = None,
    project_goal: str | None = None,
    target_audience: str | None = None,
) -> str:
    blocks: list[str] = []
    if prompt_file is not None:
        blocks.append(prompt_file.read_text(encoding="utf-8").strip())
    elif prompt:
        blocks.append(prompt.strip())

    metadata: list[str] = []
    if scene:
        metadata.append(f"编排场景：第{normalize_scene_number(scene)}场")
    if platform:
        metadata.append(f"平台：{platform.strip()}")
    if project_goal:
        metadata.append(f"项目目标：{project_goal.strip()}")
    if target_audience:
        metadata.append(f"目标观众：{target_audience.strip()}")
    if metadata:
        blocks.append("\n".join(metadata))

    request_text = "\n\n".join(block for block in blocks if block)
    if not request_text:
        raise ValueError("请通过 --prompt、--prompt-file、--scene 或 --project-goal 提供总控编排需求。")
    return request_text


def build_orchestration_inventory(
    project_root: Path,
    scene: str | None,
    input_path: Path | None = None,
    revision_pack: Path | None = None,
    retention_report: Path | None = None,
    director_pack: Path | None = None,
    storyboard_pack: Path | None = None,
    consistency_pack: Path | None = None,
    audio_pack: Path | None = None,
    editing_pack: Path | None = None,
    publishing_pack: Path | None = None,
) -> str:
    scene_number = normalize_scene_number(scene) if scene else "00"
    overrides = {
        "script": input_path,
        "revision": revision_pack,
        "retention": retention_report,
        "director": director_pack,
        "storyboard": storyboard_pack,
        "consistency": consistency_pack,
        "audio": audio_pack,
        "editing": editing_pack,
        "publishing": publishing_pack,
    }

    rows: list[tuple[str, str, str]] = []
    first_gap: str | None = None
    for stage in PIPELINE_STAGES:
        path = overrides[stage.key]
        if path is None and stage.path_template is not None and scene:
            path = project_root / stage.path_template.format(scene=scene_number)

        status, display_path = _stage_status(project_root, path)
        if first_gap is None and status != "已具备":
            first_gap = stage.label
        rows.append((stage.label, status, display_path))

    lines = [
        "| 环节 | 状态 | 路径 |",
        "| --- | --- | --- |",
    ]
    for label, status, display_path in rows:
        lines.append(f"| {label} | {status} | {display_path} |")

    if first_gap:
        lines.append("")
        lines.append(f"优先补齐：{first_gap}")
    else:
        lines.append("")
        lines.append("优先补齐：无，主流水线材料已具备。")
    return "\n".join(lines)


def _stage_status(project_root: Path, path: Path | None) -> tuple[str, str]:
    if path is None:
        return "缺失", "未提供"
    if path.exists():
        return "已具备", _display_path(project_root, path)
    dry_run_path = _dry_run_variant(path)
    if dry_run_path.exists():
        return "仅有dry-run", _display_path(project_root, dry_run_path)
    return "缺失", _display_path(project_root, path)


def _dry_run_variant(path: Path) -> Path:
    if path.suffix:
        return path.with_name(f"{path.stem}.dry-run{path.suffix}")
    return path.with_name(f"{path.name}.dry-run")


def _display_path(project_root: Path, path: Path) -> str:
    try:
        return str(path.relative_to(project_root))
    except ValueError:
        return str(path)


def build_orchestration_dry_run_output(
    request_text: str,
    inventory_context: str,
    skill_context: str,
    project_goal: str | None = None,
    platform: str | None = None,
    target_audience: str | None = None,
    scene: str | None = None,
) -> str:
    prompt = build_orchestration_prompt(
        request_text=request_text,
        inventory_context=inventory_context,
        skill_context=skill_context,
        project_goal=project_goal,
        platform=platform,
        target_audience=target_audience,
        scene=scene,
    )
    return f"# 总控编排本地预览\n\n未调用 OpenAI API，未外发项目材料或生产清单。\n\n```text\n{prompt}\n```"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="生成 AI 短片总控编排计划。")
    parser.add_argument("--prompt", help="总控编排需求。")
    parser.add_argument("--prompt-file", help="从 Markdown/Text 文件读取总控编排需求。")
    parser.add_argument("--project-goal", help="项目目标，例如 完成第04场发布版。")
    parser.add_argument("--platform", default="抖音", help="目标平台，例如 抖音、快手、视频号。")
    parser.add_argument("--target-audience", help="目标观众，例如 18-35短剧用户。")
    parser.add_argument("--scene", help="场景编号，例如 04 或 4。")
    parser.add_argument("--input", help="剧本或场景 Markdown 文件路径。")
    parser.add_argument("--revision-pack", help="可选：剧本审校改稿包路径。")
    parser.add_argument("--retention-report", help="可选：留存策略报告路径。")
    parser.add_argument("--director-pack", help="可选：导演包路径。")
    parser.add_argument("--storyboard-pack", help="可选：分镜视觉提示词包路径。")
    parser.add_argument("--consistency-pack", help="可选：角色/场景一致性控制包路径。")
    parser.add_argument("--audio-pack", help="可选：音乐音效唱腔包路径。")
    parser.add_argument("--editing-pack", help="可选：剪辑节奏包路径。")
    parser.add_argument("--publishing-pack", help="可选：发布包装包路径。")
    parser.add_argument("--output", help="输出 Markdown 文件路径。")
    parser.add_argument(
        "--model",
        default=os.environ.get("AI_SHORT_AGENT_MODEL", DEFAULT_MODEL),
        help="总控编排 agent 使用的 OpenAI 模型名称。",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="只写出本地组装好的提示词，不调用 OpenAI API。",
    )
    return parser


def _optional_path(project_root: Path, value: str | None) -> Path | None:
    if not value:
        return None
    return _resolve_path(project_root, Path(value))


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    project_root = find_project_root()
    load_dotenv_local(project_root)

    prompt_file = _optional_path(project_root, args.prompt_file)
    input_path = _optional_path(project_root, args.input)
    output_path = (
        _resolve_path(project_root, Path(args.output))
        if args.output
        else default_orchestration_output_path(project_root, args.scene)
    )

    try:
        request_text = build_orchestration_request_text(
            prompt=args.prompt,
            prompt_file=prompt_file,
            scene=args.scene,
            platform=args.platform,
            project_goal=args.project_goal,
            target_audience=args.target_audience,
        )
        inventory_context = build_orchestration_inventory(
            project_root=project_root,
            scene=args.scene,
            input_path=input_path,
            revision_pack=_optional_path(project_root, args.revision_pack),
            retention_report=_optional_path(project_root, args.retention_report),
            director_pack=_optional_path(project_root, args.director_pack),
            storyboard_pack=_optional_path(project_root, args.storyboard_pack),
            consistency_pack=_optional_path(project_root, args.consistency_pack),
            audio_pack=_optional_path(project_root, args.audio_pack),
            editing_pack=_optional_path(project_root, args.editing_pack),
            publishing_pack=_optional_path(project_root, args.publishing_pack),
        )
        skill_context = load_skill_context(project_root, ORCHESTRATOR_SKILLS)
        if args.dry_run:
            orchestration_plan = build_orchestration_dry_run_output(
                request_text=request_text,
                inventory_context=inventory_context,
                skill_context=skill_context,
                project_goal=args.project_goal,
                platform=args.platform,
                target_audience=args.target_audience,
                scene=args.scene,
            )
        else:
            if not os.environ.get("OPENAI_API_KEY"):
                parser.error("缺少 OPENAI_API_KEY。请在环境变量或项目 .env.local 中配置。")
            orchestration_plan = generate_orchestration_plan(
                request_text=request_text,
                inventory_context=inventory_context,
                skill_context=skill_context,
                model=args.model,
                project_goal=args.project_goal,
                platform=args.platform,
                target_audience=args.target_audience,
                scene=args.scene,
            )
    except FileNotFoundError as exc:
        parser.error(f"找不到文件：{exc.filename}")
    except (ValueError, SceneNotFoundError) as exc:
        parser.error(str(exc))
    except AgentDependencyError as exc:
        parser.error(str(exc))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(orchestration_plan + "\n", encoding="utf-8")
    print(f"已写入 {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
