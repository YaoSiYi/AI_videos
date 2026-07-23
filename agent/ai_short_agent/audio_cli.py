from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from .agent import AgentDependencyError
from .audio_agent import generate_audio_pack
from .audio_prompts import build_audio_prompt
from .cli import DEFAULT_MODEL, _resolve_path, find_project_root, load_dotenv_local
from .context_loader import SceneNotFoundError, load_script_scene, load_skill_context, normalize_scene_number

AUDIO_SKILLS = ["yuju-audio-soundscape", "yuju-opera-style", "visual-storyboard-prompter"]


def default_audio_output_path(project_root: Path, scene: str | None) -> Path:
    if scene:
        filename = f"scene-{normalize_scene_number(scene)}-audio-pack.md"
    else:
        filename = "audio-pack.md"
    return project_root / "outputs" / "audio" / filename


def build_audio_request_text(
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
        metadata.append(f"音频场景：第{normalize_scene_number(scene)}场")
    if platform:
        metadata.append(f"平台：{platform.strip()}")
    if duration:
        metadata.append(f"时长：{duration.strip()}")
    if metadata:
        blocks.append("\n".join(metadata))

    request_text = "\n\n".join(block for block in blocks if block)
    if not request_text:
        raise ValueError("请通过 --prompt、--prompt-file 或 --scene 提供音乐音效唱腔需求。")
    return request_text


def build_audio_dry_run_output(
    request_text: str,
    script_context: str,
    storyboard_context: str,
    consistency_context: str,
    audio_reference_context: str,
    skill_context: str,
    platform: str | None = None,
    duration: str | None = None,
    audio_style: str | None = None,
) -> str:
    prompt = build_audio_prompt(
        request_text=request_text,
        script_context=script_context,
        storyboard_context=storyboard_context,
        consistency_context=consistency_context,
        audio_reference_context=audio_reference_context,
        skill_context=skill_context,
        platform=platform,
        duration=duration,
        audio_style=audio_style,
    )
    return f"# 音乐音效唱腔本地预览\n\n未调用 OpenAI API，未外发剧本、分镜包、一致性包或音频参考。\n\n```text\n{prompt}\n```"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="生成音乐、音效、豫剧唱腔和AI音频提示词包。")
    parser.add_argument("--prompt", help="音乐音效唱腔设计需求。")
    parser.add_argument("--prompt-file", help="从 Markdown/Text 文件读取音频设计需求。")
    parser.add_argument("--input", help="剧本或场景 Markdown 文件路径。")
    parser.add_argument("--scene", help="场景编号，例如 04 或 4。传入后会从 --input 中抽取对应分场。")
    parser.add_argument("--storyboard-pack", help="可选：分镜视觉提示词包 Markdown 路径。")
    parser.add_argument("--consistency-pack", help="可选：角色/场景一致性控制包 Markdown 路径。")
    parser.add_argument("--audio-ref", help="可选：音效与剪辑节奏参考 Markdown 路径。")
    parser.add_argument("--platform", default="抖音", help="目标平台，例如 抖音、快手、视频号。")
    parser.add_argument("--duration", help="目标时长，例如 60秒、90秒。")
    parser.add_argument("--audio-style", help="声音风格，例如 豫剧悲壮电影感。")
    parser.add_argument("--output", help="输出 Markdown 文件路径。")
    parser.add_argument(
        "--model",
        default=os.environ.get("AI_SHORT_AGENT_MODEL", DEFAULT_MODEL),
        help="音乐音效唱腔 agent 使用的 OpenAI 模型名称。",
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
    consistency_path = (
        _resolve_path(project_root, Path(args.consistency_pack))
        if args.consistency_pack
        else None
    )
    audio_ref_path = _resolve_path(project_root, Path(args.audio_ref)) if args.audio_ref else None
    output_path = (
        _resolve_path(project_root, Path(args.output))
        if args.output
        else default_audio_output_path(project_root, args.scene)
    )

    try:
        request_text = build_audio_request_text(
            prompt=args.prompt,
            prompt_file=prompt_file,
            scene=args.scene,
            platform=args.platform,
            duration=args.duration,
        )
        if input_path is None:
            script_context = "未提供剧本文本。请基于分镜、一致性包和音频参考做声音设计。"
        elif args.scene:
            script_context = load_script_scene(input_path, args.scene)
        else:
            script_context = input_path.read_text(encoding="utf-8").strip()
        storyboard_context = _read_optional_context(
            storyboard_path,
            "未提供分镜提示词包。请基于剧本文本推导镜头和声音节点。",
        )
        consistency_context = _read_optional_context(
            consistency_path,
            "未提供一致性控制包。请基于剧本文本和分镜保持角色、场景和道具声音一致。",
        )
        audio_reference_context = _read_optional_context(
            audio_ref_path,
            "未提供音效与剪辑节奏参考。请基于剧本文本、分镜和题材自行设计。",
        )
        skill_context = load_skill_context(project_root, AUDIO_SKILLS)
        if args.dry_run:
            audio_pack = build_audio_dry_run_output(
                request_text=request_text,
                script_context=script_context,
                storyboard_context=storyboard_context,
                consistency_context=consistency_context,
                audio_reference_context=audio_reference_context,
                skill_context=skill_context,
                platform=args.platform,
                duration=args.duration,
                audio_style=args.audio_style,
            )
        else:
            if not os.environ.get("OPENAI_API_KEY"):
                parser.error("缺少 OPENAI_API_KEY。请在环境变量或项目 .env.local 中配置。")
            audio_pack = generate_audio_pack(
                request_text=request_text,
                script_context=script_context,
                storyboard_context=storyboard_context,
                consistency_context=consistency_context,
                audio_reference_context=audio_reference_context,
                skill_context=skill_context,
                model=args.model,
                platform=args.platform,
                duration=args.duration,
                audio_style=args.audio_style,
            )
    except FileNotFoundError as exc:
        parser.error(f"找不到文件：{exc.filename}")
    except (ValueError, SceneNotFoundError) as exc:
        parser.error(str(exc))
    except AgentDependencyError as exc:
        parser.error(str(exc))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(audio_pack + "\n", encoding="utf-8")
    print(f"已写入 {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
