from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from .agent import AgentDependencyError
from .cli import DEFAULT_MODEL, _resolve_path, find_project_root, load_dotenv_local
from .context_loader import SceneNotFoundError, load_script_scene, load_skill_context, normalize_scene_number
from .consistency_agent import generate_consistency_pack
from .consistency_prompts import build_consistency_prompt

CONSISTENCY_SKILLS = ["visual-consistency-keeper", "visual-storyboard-prompter", "yuju-opera-style"]


def default_consistency_output_path(project_root: Path, scene: str | None) -> Path:
    if scene:
        filename = f"scene-{normalize_scene_number(scene)}-consistency-pack.md"
    else:
        filename = "consistency-pack.md"
    return project_root / "outputs" / "consistency" / filename


def build_consistency_request_text(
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
        metadata.append(f"一致性场景：第{normalize_scene_number(scene)}场")
    if target_tool:
        metadata.append(f"目标工具：{target_tool.strip()}")
    if aspect_ratio:
        metadata.append(f"画幅：{aspect_ratio.strip()}")
    if metadata:
        blocks.append("\n".join(metadata))

    request_text = "\n\n".join(block for block in blocks if block)
    if not request_text:
        raise ValueError("请通过 --prompt、--prompt-file 或 --scene 提供角色场景一致性需求。")
    return request_text


def build_consistency_dry_run_output(
    request_text: str,
    script_context: str,
    storyboard_context: str,
    character_context: str,
    scene_context: str,
    skill_context: str,
    target_tool: str | None = None,
    aspect_ratio: str | None = None,
) -> str:
    prompt = build_consistency_prompt(
        request_text=request_text,
        script_context=script_context,
        storyboard_context=storyboard_context,
        character_context=character_context,
        scene_context=scene_context,
        skill_context=skill_context,
        target_tool=target_tool,
        aspect_ratio=aspect_ratio,
    )
    return f"# 角色场景一致性本地预览\n\n未调用 OpenAI API，未外发剧本、分镜包或参考资料。\n\n```text\n{prompt}\n```"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="生成角色/场景一致性控制包。")
    parser.add_argument("--prompt", help="一致性控制需求。")
    parser.add_argument("--prompt-file", help="从 Markdown/Text 文件读取一致性需求。")
    parser.add_argument("--input", help="剧本或场景 Markdown 文件路径。")
    parser.add_argument("--scene", help="场景编号，例如 04 或 4。传入后会从 --input 中抽取对应分场。")
    parser.add_argument("--storyboard-pack", help="可选：分镜视觉提示词包 Markdown 路径。")
    parser.add_argument("--character-ref", help="可选：角色设定/角色提示词 Markdown 路径。")
    parser.add_argument("--scene-ref", help="可选：场景设定/场景提示词 Markdown 路径。")
    parser.add_argument("--target-tool", default="可灵", help="目标工具，例如 可灵、即梦、Runway、Midjourney。")
    parser.add_argument("--aspect-ratio", default="9:16", help="画幅，例如 9:16、16:9、1:1。")
    parser.add_argument("--output", help="输出 Markdown 文件路径。")
    parser.add_argument(
        "--model",
        default=os.environ.get("AI_SHORT_AGENT_MODEL", DEFAULT_MODEL),
        help="一致性 agent 使用的 OpenAI 模型名称。",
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
    character_path = (
        _resolve_path(project_root, Path(args.character_ref))
        if args.character_ref
        else None
    )
    scene_path = (
        _resolve_path(project_root, Path(args.scene_ref))
        if args.scene_ref
        else None
    )
    output_path = (
        _resolve_path(project_root, Path(args.output))
        if args.output
        else default_consistency_output_path(project_root, args.scene)
    )

    try:
        request_text = build_consistency_request_text(
            prompt=args.prompt,
            prompt_file=prompt_file,
            scene=args.scene,
            target_tool=args.target_tool,
            aspect_ratio=args.aspect_ratio,
        )
        if input_path is None:
            script_context = "未提供剧本文本。请基于分镜和参考资料做一致性控制。"
        elif args.scene:
            script_context = load_script_scene(input_path, args.scene)
        else:
            script_context = input_path.read_text(encoding="utf-8").strip()
        storyboard_context = _read_optional_context(
            storyboard_path,
            "未提供分镜提示词包。请基于剧本文本和参考资料建立一致性控制。",
        )
        character_context = _read_optional_context(
            character_path,
            "未提供角色设定参考。请从剧本文本和分镜中提取角色视觉档案。",
        )
        scene_context = _read_optional_context(
            scene_path,
            "未提供场景设定参考。请从剧本文本和分镜中提取场景视觉档案。",
        )
        skill_context = load_skill_context(project_root, CONSISTENCY_SKILLS)
        if args.dry_run:
            consistency_pack = build_consistency_dry_run_output(
                request_text=request_text,
                script_context=script_context,
                storyboard_context=storyboard_context,
                character_context=character_context,
                scene_context=scene_context,
                skill_context=skill_context,
                target_tool=args.target_tool,
                aspect_ratio=args.aspect_ratio,
            )
        else:
            if not os.environ.get("OPENAI_API_KEY"):
                parser.error("缺少 OPENAI_API_KEY。请在环境变量或项目 .env.local 中配置。")
            consistency_pack = generate_consistency_pack(
                request_text=request_text,
                script_context=script_context,
                storyboard_context=storyboard_context,
                character_context=character_context,
                scene_context=scene_context,
                skill_context=skill_context,
                model=args.model,
                target_tool=args.target_tool,
                aspect_ratio=args.aspect_ratio,
            )
    except FileNotFoundError as exc:
        parser.error(f"找不到文件：{exc.filename}")
    except (ValueError, SceneNotFoundError) as exc:
        parser.error(str(exc))
    except AgentDependencyError as exc:
        parser.error(str(exc))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(consistency_pack + "\n", encoding="utf-8")
    print(f"已写入 {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
