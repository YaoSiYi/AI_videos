from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from .agent import AgentDependencyError
from .cli import DEFAULT_MODEL, _resolve_path, find_project_root, load_dotenv_local
from .context_loader import SceneNotFoundError, load_script_scene, load_skill_context, normalize_scene_number
from .storyboard_agent import generate_storyboard_pack
from .storyboard_prompts import build_storyboard_prompt

STORYBOARD_SKILLS = ["visual-storyboard-prompter", "action-line-sketch", "yuju-opera-style"]


def default_storyboard_output_path(project_root: Path, scene: str | None) -> Path:
    if scene:
        filename = f"scene-{normalize_scene_number(scene)}-storyboard-pack.md"
    else:
        filename = "storyboard-pack.md"
    return project_root / "outputs" / "storyboard" / filename


def build_storyboard_request_text(
    prompt: str | None,
    prompt_file: Path | None,
    scene: str | None = None,
    target_tool: str | None = None,
    aspect_ratio: str | None = None,
) -> str:
    blocks: list[str] = []
    if prompt_file is not None:
        blocks.append(prompt_file.read_text(encoding="utf-8").strip())
    elif prompt:
        blocks.append(prompt.strip())

    metadata: list[str] = []
    if scene:
        metadata.append(f"分镜场景：第{normalize_scene_number(scene)}场")
    if target_tool:
        metadata.append(f"目标工具：{target_tool.strip()}")
    if aspect_ratio:
        metadata.append(f"画幅：{aspect_ratio.strip()}")
    if metadata:
        blocks.append("\n".join(metadata))

    request_text = "\n\n".join(block for block in blocks if block)
    if not request_text:
        raise ValueError("请通过 --prompt、--prompt-file 或 --scene 提供分镜视觉提示词需求。")
    return request_text


def build_storyboard_dry_run_output(
    request_text: str,
    script_context: str,
    director_context: str,
    skill_context: str,
    target_tool: str | None = None,
    aspect_ratio: str | None = None,
    visual_style: str | None = None,
) -> str:
    prompt = build_storyboard_prompt(
        request_text=request_text,
        script_context=script_context,
        director_context=director_context,
        skill_context=skill_context,
        target_tool=target_tool,
        aspect_ratio=aspect_ratio,
        visual_style=visual_style,
    )
    return f"# 分镜视觉提示词本地预览\n\n未调用 OpenAI API，未外发剧本、导演包或 skill 内容。\n\n```text\n{prompt}\n```"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="生成分镜表与AI视频视觉提示词包。")
    parser.add_argument("--prompt", help="分镜视觉提示词需求。")
    parser.add_argument("--prompt-file", help="从 Markdown/Text 文件读取分镜需求。")
    parser.add_argument("--input", help="剧本或场景 Markdown 文件路径。")
    parser.add_argument("--scene", help="场景编号，例如 04 或 4。传入后会从 --input 中抽取对应分场。")
    parser.add_argument("--director-pack", help="可选：导演包 Markdown 路径，用于读取镜头意图。")
    parser.add_argument("--target-tool", default="可灵", help="目标工具，例如 可灵、即梦、Runway、Midjourney。")
    parser.add_argument("--aspect-ratio", default="9:16", help="画幅，例如 9:16、16:9、1:1。")
    parser.add_argument("--visual-style", help="统一视觉风格，例如 抗战时期豫剧舞台电影感。")
    parser.add_argument("--output", help="输出 Markdown 文件路径。")
    parser.add_argument(
        "--model",
        default=os.environ.get("AI_SHORT_AGENT_MODEL", DEFAULT_MODEL),
        help="分镜视觉提示词 agent 使用的 OpenAI 模型名称。",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="只写出本地组装好的提示词，不调用 OpenAI API。",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    project_root = find_project_root()
    load_dotenv_local(project_root)

    prompt_file = _resolve_path(project_root, Path(args.prompt_file)) if args.prompt_file else None
    input_path = _resolve_path(project_root, Path(args.input)) if args.input else None
    director_path = (
        _resolve_path(project_root, Path(args.director_pack))
        if args.director_pack
        else None
    )
    output_path = (
        _resolve_path(project_root, Path(args.output))
        if args.output
        else default_storyboard_output_path(project_root, args.scene)
    )

    try:
        request_text = build_storyboard_request_text(
            prompt=args.prompt,
            prompt_file=prompt_file,
            scene=args.scene,
            target_tool=args.target_tool,
            aspect_ratio=args.aspect_ratio,
        )
        if input_path is None:
            script_context = "未提供剧本文本。请基于分镜需求和导演包做视觉提示词。"
        elif args.scene:
            script_context = load_script_scene(input_path, args.scene)
        else:
            script_context = input_path.read_text(encoding="utf-8").strip()
        director_context = (
            director_path.read_text(encoding="utf-8").strip()
            if director_path
            else "未提供导演包。请从剧本文本中推导镜头意图。"
        )
        skill_context = load_skill_context(project_root, STORYBOARD_SKILLS)
        if args.dry_run:
            storyboard_pack = build_storyboard_dry_run_output(
                request_text=request_text,
                script_context=script_context,
                director_context=director_context,
                skill_context=skill_context,
                target_tool=args.target_tool,
                aspect_ratio=args.aspect_ratio,
                visual_style=args.visual_style,
            )
        else:
            if not os.environ.get("OPENAI_API_KEY"):
                parser.error("缺少 OPENAI_API_KEY。请在环境变量或项目 .env.local 中配置。")
            storyboard_pack = generate_storyboard_pack(
                request_text=request_text,
                script_context=script_context,
                director_context=director_context,
                skill_context=skill_context,
                model=args.model,
                target_tool=args.target_tool,
                aspect_ratio=args.aspect_ratio,
                visual_style=args.visual_style,
            )
    except FileNotFoundError as exc:
        parser.error(f"找不到文件：{exc.filename}")
    except (ValueError, SceneNotFoundError) as exc:
        parser.error(str(exc))
    except AgentDependencyError as exc:
        parser.error(str(exc))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(storyboard_pack + "\n", encoding="utf-8")
    print(f"已写入 {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
