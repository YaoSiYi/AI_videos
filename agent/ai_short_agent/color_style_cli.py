from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from .agent import AgentDependencyError
from .cli import DEFAULT_MODEL, _resolve_path, find_project_root, load_dotenv_local
from .color_style_agent import generate_color_style_card
from .color_style_prompts import build_color_style_prompt
from .context_loader import SceneNotFoundError, load_script_scene, load_skill_context, normalize_scene_number

COLOR_STYLE_SKILLS = [
    "script-color-style-card",
    "yuju-opera-style",
    "visual-storyboard-prompter",
    "visual-consistency-keeper",
]


def default_color_style_output_path(project_root: Path, scene: str | None) -> Path:
    if scene:
        filename = f"scene-{normalize_scene_number(scene)}-color-style-card.md"
    else:
        filename = "color-style-card.md"
    return project_root / "outputs" / "color-style" / filename


def build_color_style_request_text(
    prompt: str | None,
    prompt_file: Path | None,
    scene: str | None = None,
    platform: str | None = None,
    target_use: str | None = None,
    style_goal: str | None = None,
) -> str:
    blocks: list[str] = []
    if prompt_file is not None:
        blocks.append(prompt_file.read_text(encoding="utf-8").strip())
    elif prompt:
        blocks.append(prompt.strip())

    metadata: list[str] = []
    if scene:
        metadata.append(f"色卡场景：第{normalize_scene_number(scene)}场")
    if platform:
        metadata.append(f"平台：{platform.strip()}")
    if target_use:
        metadata.append(f"使用场景：{target_use.strip()}")
    if style_goal:
        metadata.append(f"审美目标：{style_goal.strip()}")
    if metadata:
        blocks.append("\n".join(metadata))

    request_text = "\n\n".join(block for block in blocks if block)
    if not request_text:
        raise ValueError("请通过 --prompt、--prompt-file、--input 或 --scene 提供色调美术需求。")
    return request_text


def build_color_style_dry_run_output(
    request_text: str,
    script_context: str,
    visual_context: str,
    skill_context: str,
    platform: str | None = None,
    target_use: str | None = None,
    style_goal: str | None = None,
    scene: str | None = None,
) -> str:
    prompt = build_color_style_prompt(
        request_text=request_text,
        script_context=script_context,
        visual_context=visual_context,
        skill_context=skill_context,
        platform=platform,
        target_use=target_use,
        style_goal=style_goal,
        scene=scene,
    )
    return f"# 色调美术风格色卡本地预览\n\n未调用 OpenAI API，未外发剧本、视觉参考或色彩资料。\n\n```text\n{prompt}\n```"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="生成剧本专属色调/美术风格色卡。")
    parser.add_argument("--prompt", help="色调美术需求。")
    parser.add_argument("--prompt-file", help="从 Markdown/Text 文件读取色调美术需求。")
    parser.add_argument("--input", help="剧本或场景 Markdown 文件路径。")
    parser.add_argument("--scene", help="场景编号，例如 04 或 4。传入后会从 --input 中抽取对应分场。")
    parser.add_argument(
        "--visual-ref",
        action="append",
        dest="visual_refs",
        help="可选：角色设定、场景设定、分镜包或参考色彩资料，可重复传入。",
    )
    parser.add_argument("--platform", default="抖音", help="目标平台，例如 抖音、快手、视频号。")
    parser.add_argument("--target-use", help="使用场景，例如 AI视频/分镜/海报/发布封面。")
    parser.add_argument("--style-goal", help="审美目标，例如 克制悲壮、河南豫剧、电影感。")
    parser.add_argument("--output", help="输出 Markdown 文件路径。")
    parser.add_argument(
        "--model",
        default=os.environ.get("AI_SHORT_AGENT_MODEL", DEFAULT_MODEL),
        help="色调美术风格 agent 使用的 OpenAI 模型名称。",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="只写出本地组装好的提示词，不调用 OpenAI API。",
    )
    return parser


def _read_visual_context(paths: list[Path] | None) -> str:
    if not paths:
        return "未提供额外视觉参考。请仅基于剧本文本提炼色调与美术风格。"
    blocks: list[str] = []
    for path in paths:
        blocks.append(f"## {path.name}\n\n{path.read_text(encoding='utf-8').strip()}")
    return "\n\n".join(blocks)


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    project_root = find_project_root()
    load_dotenv_local(project_root)

    prompt_file = _resolve_path(project_root, Path(args.prompt_file)) if args.prompt_file else None
    input_path = _resolve_path(project_root, Path(args.input)) if args.input else None
    visual_paths = (
        [_resolve_path(project_root, Path(path)) for path in args.visual_refs]
        if args.visual_refs
        else None
    )
    output_path = (
        _resolve_path(project_root, Path(args.output))
        if args.output
        else default_color_style_output_path(project_root, args.scene)
    )

    try:
        request_text = build_color_style_request_text(
            prompt=args.prompt,
            prompt_file=prompt_file,
            scene=args.scene,
            platform=args.platform,
            target_use=args.target_use,
            style_goal=args.style_goal,
        )
        if input_path is None:
            script_context = "未提供剧本文本。请基于色调美术需求和视觉参考生成风格色卡。"
        elif args.scene:
            script_context = load_script_scene(input_path, args.scene)
        else:
            script_context = input_path.read_text(encoding="utf-8").strip()
        visual_context = _read_visual_context(visual_paths)
        skill_context = load_skill_context(project_root, COLOR_STYLE_SKILLS)
        if args.dry_run:
            color_style_card = build_color_style_dry_run_output(
                request_text=request_text,
                script_context=script_context,
                visual_context=visual_context,
                skill_context=skill_context,
                platform=args.platform,
                target_use=args.target_use,
                style_goal=args.style_goal,
                scene=args.scene,
            )
        else:
            if not os.environ.get("OPENAI_API_KEY"):
                parser.error("缺少 OPENAI_API_KEY。请在环境变量或项目 .env.local 中配置。")
            color_style_card = generate_color_style_card(
                request_text=request_text,
                script_context=script_context,
                visual_context=visual_context,
                skill_context=skill_context,
                model=args.model,
                platform=args.platform,
                target_use=args.target_use,
                style_goal=args.style_goal,
                scene=args.scene,
            )
    except FileNotFoundError as exc:
        parser.error(f"找不到文件：{exc.filename}")
    except (ValueError, SceneNotFoundError) as exc:
        parser.error(str(exc))
    except AgentDependencyError as exc:
        parser.error(str(exc))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(color_style_card + "\n", encoding="utf-8")
    print(f"已写入 {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
