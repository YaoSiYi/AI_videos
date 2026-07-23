from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from .agent import AgentDependencyError
from .cli import DEFAULT_MODEL, _resolve_path, find_project_root, load_dotenv_local
from .context_loader import SceneNotFoundError, load_script_scene, load_skill_context, normalize_scene_number
from .publishing_agent import generate_publishing_pack
from .publishing_prompts import build_publishing_prompt

PUBLISHING_SKILLS = [
    "publishing-psychology-packager",
    "audience-retention-psychology",
    "douyin-algorithm-radar",
]


def default_publishing_output_path(project_root: Path, scene: str | None) -> Path:
    if scene:
        filename = f"scene-{normalize_scene_number(scene)}-publishing-pack.md"
    else:
        filename = "publishing-pack.md"
    return project_root / "outputs" / "publishing" / filename


def build_publishing_request_text(
    prompt: str | None,
    prompt_file: Path | None,
    scene: str | None = None,
    platform: str | None = None,
    target_audience: str | None = None,
    publish_goal: str | None = None,
) -> str:
    blocks: list[str] = []
    if prompt_file is not None:
        blocks.append(prompt_file.read_text(encoding="utf-8").strip())
    elif prompt:
        blocks.append(prompt.strip())

    metadata: list[str] = []
    if scene:
        metadata.append(f"发布场景：第{normalize_scene_number(scene)}场")
    if platform:
        metadata.append(f"平台：{platform.strip()}")
    if target_audience:
        metadata.append(f"目标观众：{target_audience.strip()}")
    if publish_goal:
        metadata.append(f"发布目标：{publish_goal.strip()}")
    if metadata:
        blocks.append("\n".join(metadata))

    request_text = "\n\n".join(block for block in blocks if block)
    if not request_text:
        raise ValueError("请通过 --prompt、--prompt-file 或 --scene 提供发布包装需求。")
    return request_text


def build_publishing_dry_run_output(
    request_text: str,
    script_context: str,
    editing_context: str,
    retention_context: str,
    skill_context: str,
    platform: str | None = None,
    target_audience: str | None = None,
    publish_goal: str | None = None,
    package_style: str | None = None,
) -> str:
    prompt = build_publishing_prompt(
        request_text=request_text,
        script_context=script_context,
        editing_context=editing_context,
        retention_context=retention_context,
        skill_context=skill_context,
        platform=platform,
        target_audience=target_audience,
        publish_goal=publish_goal,
        package_style=package_style,
    )
    return f"# 发布包装本地预览\n\n未调用 OpenAI API，未外发剧本、剪辑包、留存报告或发布资料。\n\n```text\n{prompt}\n```"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="生成短视频发布包装方案。")
    parser.add_argument("--prompt", help="发布包装需求。")
    parser.add_argument("--prompt-file", help="从 Markdown/Text 文件读取发布包装需求。")
    parser.add_argument("--input", help="剧本或场景 Markdown 文件路径。")
    parser.add_argument("--scene", help="场景编号，例如 04 或 4。传入后会从 --input 中抽取对应分场。")
    parser.add_argument("--editing-pack", help="可选：剪辑节奏包 Markdown 路径。")
    parser.add_argument("--retention-report", help="可选：留存策略报告 Markdown 路径。")
    parser.add_argument("--platform", default="抖音", help="目标平台，例如 抖音、快手、视频号。")
    parser.add_argument("--target-audience", help="目标观众，例如 18-35短剧用户。")
    parser.add_argument("--publish-goal", help="发布目标，例如 提高点击、评论和转发。")
    parser.add_argument("--package-style", help="包装气质，例如 悲壮热血、悬疑反转、国风燃向。")
    parser.add_argument("--output", help="输出 Markdown 文件路径。")
    parser.add_argument(
        "--model",
        default=os.environ.get("AI_SHORT_AGENT_MODEL", DEFAULT_MODEL),
        help="发布包装 agent 使用的 OpenAI 模型名称。",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="只写出本地组装好的提示词，不调用 OpenAI API。",
    )
    return parser


def _read_optional_context(path: Path | None, fallback: str) -> str:
    if path is None:
        return fallback
    return path.read_text(encoding="utf-8").strip()


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    project_root = find_project_root()
    load_dotenv_local(project_root)

    prompt_file = _resolve_path(project_root, Path(args.prompt_file)) if args.prompt_file else None
    input_path = _resolve_path(project_root, Path(args.input)) if args.input else None
    editing_path = (
        _resolve_path(project_root, Path(args.editing_pack))
        if args.editing_pack
        else None
    )
    retention_path = (
        _resolve_path(project_root, Path(args.retention_report))
        if args.retention_report
        else None
    )
    output_path = (
        _resolve_path(project_root, Path(args.output))
        if args.output
        else default_publishing_output_path(project_root, args.scene)
    )

    try:
        request_text = build_publishing_request_text(
            prompt=args.prompt,
            prompt_file=prompt_file,
            scene=args.scene,
            platform=args.platform,
            target_audience=args.target_audience,
            publish_goal=args.publish_goal,
        )
        if input_path is None:
            script_context = "未提供剧本文本。请基于剪辑包和留存报告做发布包装。"
        elif args.scene:
            script_context = load_script_scene(input_path, args.scene)
        else:
            script_context = input_path.read_text(encoding="utf-8").strip()
        editing_context = _read_optional_context(
            editing_path,
            "未提供剪辑节奏包。请基于剧本文本和留存报告推导发布高光点。",
        )
        retention_context = _read_optional_context(
            retention_path,
            "未提供留存报告。请按短视频通用点击、完播、评论和转发心理推导。",
        )
        skill_context = load_skill_context(project_root, PUBLISHING_SKILLS)
        if args.dry_run:
            publishing_pack = build_publishing_dry_run_output(
                request_text=request_text,
                script_context=script_context,
                editing_context=editing_context,
                retention_context=retention_context,
                skill_context=skill_context,
                platform=args.platform,
                target_audience=args.target_audience,
                publish_goal=args.publish_goal,
                package_style=args.package_style,
            )
        else:
            if not os.environ.get("OPENAI_API_KEY"):
                parser.error("缺少 OPENAI_API_KEY。请在环境变量或项目 .env.local 中配置。")
            publishing_pack = generate_publishing_pack(
                request_text=request_text,
                script_context=script_context,
                editing_context=editing_context,
                retention_context=retention_context,
                skill_context=skill_context,
                model=args.model,
                platform=args.platform,
                target_audience=args.target_audience,
                publish_goal=args.publish_goal,
                package_style=args.package_style,
            )
    except FileNotFoundError as exc:
        parser.error(f"找不到文件：{exc.filename}")
    except (ValueError, SceneNotFoundError) as exc:
        parser.error(str(exc))
    except AgentDependencyError as exc:
        parser.error(str(exc))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(publishing_pack + "\n", encoding="utf-8")
    print(f"已写入 {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
