from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from .agent import AgentDependencyError
from .cli import DEFAULT_MODEL, _resolve_path, find_project_root, load_dotenv_local
from .context_loader import SceneNotFoundError, load_script_scene, load_skill_context, normalize_scene_number
from .editing_agent import generate_editing_pack
from .editing_prompts import build_editing_prompt

EDITING_SKILLS = ["short-video-editing-rhythm", "yuju-audio-soundscape", "audience-retention-psychology"]


def default_editing_output_path(project_root: Path, scene: str | None) -> Path:
    if scene:
        filename = f"scene-{normalize_scene_number(scene)}-editing-pack.md"
    else:
        filename = "editing-pack.md"
    return project_root / "outputs" / "editing" / filename


def build_editing_request_text(
    prompt: str | None,
    prompt_file: Path | None,
    scene: str | None = None,
    platform: str | None = None,
    duration: str | None = None,
) -> str:
    blocks: list[str] = []
    if prompt_file is not None:
        blocks.append(prompt_file.read_text(encoding="utf-8").strip())
    elif prompt:
        blocks.append(prompt.strip())

    metadata: list[str] = []
    if scene:
        metadata.append(f"剪辑场景：第{normalize_scene_number(scene)}场")
    if platform:
        metadata.append(f"平台：{platform.strip()}")
    if duration:
        metadata.append(f"时长：{duration.strip()}")
    if metadata:
        blocks.append("\n".join(metadata))

    request_text = "\n\n".join(block for block in blocks if block)
    if not request_text:
        raise ValueError("请通过 --prompt、--prompt-file 或 --scene 提供剪辑节奏需求。")
    return request_text


def build_editing_dry_run_output(
    request_text: str,
    script_context: str,
    storyboard_context: str,
    audio_context: str,
    retention_context: str,
    skill_context: str,
    platform: str | None = None,
    duration: str | None = None,
    pace_style: str | None = None,
) -> str:
    prompt = build_editing_prompt(
        request_text=request_text,
        script_context=script_context,
        storyboard_context=storyboard_context,
        audio_context=audio_context,
        retention_context=retention_context,
        skill_context=skill_context,
        platform=platform,
        duration=duration,
        pace_style=pace_style,
    )
    return f"# 剪辑节奏本地预览\n\n未调用 OpenAI API，未外发剧本、分镜包、音频包或留存报告。\n\n```text\n{prompt}\n```"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="生成短视频剪辑节奏方案。")
    parser.add_argument("--prompt", help="剪辑节奏需求。")
    parser.add_argument("--prompt-file", help="从 Markdown/Text 文件读取剪辑需求。")
    parser.add_argument("--input", help="剧本或场景 Markdown 文件路径。")
    parser.add_argument("--scene", help="场景编号，例如 04 或 4。传入后会从 --input 中抽取对应分场。")
    parser.add_argument("--storyboard-pack", help="可选：分镜视觉提示词包 Markdown 路径。")
    parser.add_argument("--audio-pack", help="可选：音乐音效唱腔包 Markdown 路径。")
    parser.add_argument("--retention-report", help="可选：留存策略报告 Markdown 路径。")
    parser.add_argument("--platform", default="抖音", help="目标平台，例如 抖音、快手、视频号。")
    parser.add_argument("--duration", help="目标时长，例如 60秒、90秒。")
    parser.add_argument("--pace-style", help="剪辑节奏风格，例如 紧凑悲壮、压迫留白。")
    parser.add_argument("--output", help="输出 Markdown 文件路径。")
    parser.add_argument(
        "--model",
        default=os.environ.get("AI_SHORT_AGENT_MODEL", DEFAULT_MODEL),
        help="剪辑节奏 agent 使用的 OpenAI 模型名称。",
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
    storyboard_path = (
        _resolve_path(project_root, Path(args.storyboard_pack))
        if args.storyboard_pack
        else None
    )
    audio_path = _resolve_path(project_root, Path(args.audio_pack)) if args.audio_pack else None
    retention_path = (
        _resolve_path(project_root, Path(args.retention_report))
        if args.retention_report
        else None
    )
    output_path = (
        _resolve_path(project_root, Path(args.output))
        if args.output
        else default_editing_output_path(project_root, args.scene)
    )

    try:
        request_text = build_editing_request_text(
            prompt=args.prompt,
            prompt_file=prompt_file,
            scene=args.scene,
            platform=args.platform,
            duration=args.duration,
        )
        if input_path is None:
            script_context = "未提供剧本文本。请基于分镜、音频包和留存报告做剪辑节奏。"
        elif args.scene:
            script_context = load_script_scene(input_path, args.scene)
        else:
            script_context = input_path.read_text(encoding="utf-8").strip()
        storyboard_context = _read_optional_context(
            storyboard_path,
            "未提供分镜提示词包。请基于剧本文本推导镜头时长和剪辑点。",
        )
        audio_context = _read_optional_context(
            audio_path,
            "未提供音乐音效唱腔包。请基于剧本文本和分镜推导声音卡点。",
        )
        retention_context = _read_optional_context(
            retention_path,
            "未提供留存报告。请按短视频通用 3秒、15秒、30秒节点复核。",
        )
        skill_context = load_skill_context(project_root, EDITING_SKILLS)
        if args.dry_run:
            editing_pack = build_editing_dry_run_output(
                request_text=request_text,
                script_context=script_context,
                storyboard_context=storyboard_context,
                audio_context=audio_context,
                retention_context=retention_context,
                skill_context=skill_context,
                platform=args.platform,
                duration=args.duration,
                pace_style=args.pace_style,
            )
        else:
            if not os.environ.get("OPENAI_API_KEY"):
                parser.error("缺少 OPENAI_API_KEY。请在环境变量或项目 .env.local 中配置。")
            editing_pack = generate_editing_pack(
                request_text=request_text,
                script_context=script_context,
                storyboard_context=storyboard_context,
                audio_context=audio_context,
                retention_context=retention_context,
                skill_context=skill_context,
                model=args.model,
                platform=args.platform,
                duration=args.duration,
                pace_style=args.pace_style,
            )
    except FileNotFoundError as exc:
        parser.error(f"找不到文件：{exc.filename}")
    except (ValueError, SceneNotFoundError) as exc:
        parser.error(str(exc))
    except AgentDependencyError as exc:
        parser.error(str(exc))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(editing_pack + "\n", encoding="utf-8")
    print(f"已写入 {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
