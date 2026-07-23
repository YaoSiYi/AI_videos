from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from .agent import AgentDependencyError
from .cli import DEFAULT_MODEL, _resolve_path, find_project_root, load_dotenv_local
from .context_loader import SceneNotFoundError, load_script_scene, load_skill_context, normalize_scene_number
from .revision_agent import generate_revision_pack
from .revision_prompts import build_revision_prompt

REVISION_SKILLS = ["screenplay-revision-editor", "screenplay-master", "yuju-opera-style"]


def default_revision_output_path(project_root: Path, scene: str | None) -> Path:
    if scene:
        filename = f"scene-{normalize_scene_number(scene)}-revision-pack.md"
    else:
        filename = "revision-pack.md"
    return project_root / "docs" / "generated" / filename


def build_revision_request_text(
    prompt: str | None,
    prompt_file: Path | None,
    scene: str | None = None,
    platform: str | None = None,
    revision_mode: str | None = None,
) -> str:
    blocks: list[str] = []
    if prompt_file is not None:
        blocks.append(prompt_file.read_text(encoding="utf-8").strip())
    elif prompt:
        blocks.append(prompt.strip())

    metadata: list[str] = []
    if scene:
        metadata.append(f"审校场景：第{normalize_scene_number(scene)}场")
    if platform:
        metadata.append(f"平台：{platform.strip()}")
    if revision_mode:
        metadata.append(f"改稿模式：{revision_mode.strip()}")
    if metadata:
        blocks.append("\n".join(metadata))

    request_text = "\n\n".join(block for block in blocks if block)
    if not request_text:
        raise ValueError("请通过 --prompt、--prompt-file 或 --scene 提供审校改稿需求。")
    return request_text


def build_revision_dry_run_output(
    request_text: str,
    script_context: str,
    skill_context: str,
    retention_context: str | None = None,
    platform: str | None = None,
    revision_mode: str | None = None,
) -> str:
    prompt = build_revision_prompt(
        request_text=request_text,
        script_context=script_context,
        skill_context=skill_context,
        retention_context=retention_context,
        platform=platform,
        revision_mode=revision_mode,
    )
    return f"# 剧本审校改稿本地预览\n\n未调用 OpenAI API，未外发剧本或 skill 内容。\n\n```text\n{prompt}\n```"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="生成短剧剧本审校与改稿包。")
    parser.add_argument("--prompt", help="审校改稿需求。")
    parser.add_argument("--prompt-file", help="从 Markdown/Text 文件读取审校改稿需求。")
    parser.add_argument("--input", help="剧本或场景 Markdown 文件路径。")
    parser.add_argument("--scene", help="场景编号，例如 04 或 4。传入后会从 --input 中抽取对应分场。")
    parser.add_argument("--retention-report", help="可选：留存策略报告 Markdown 路径，用于按留存问题返修。")
    parser.add_argument("--platform", default="抖音", help="目标平台，例如 抖音、快手、微信小程序。")
    parser.add_argument("--revision-mode", default="精修", help="改稿模式，例如 小修、精修、重写。")
    parser.add_argument("--output", help="输出 Markdown 文件路径。")
    parser.add_argument(
        "--model",
        default=os.environ.get("AI_SHORT_AGENT_MODEL", DEFAULT_MODEL),
        help="审校改稿 agent 使用的 OpenAI 模型名称。",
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
    retention_path = (
        _resolve_path(project_root, Path(args.retention_report))
        if args.retention_report
        else None
    )
    output_path = (
        _resolve_path(project_root, Path(args.output))
        if args.output
        else default_revision_output_path(project_root, args.scene)
    )

    try:
        request_text = build_revision_request_text(
            prompt=args.prompt,
            prompt_file=prompt_file,
            scene=args.scene,
            platform=args.platform,
            revision_mode=args.revision_mode,
        )
        if input_path is None:
            script_context = "未提供剧本文本。请基于审校需求给出结构层面的改稿建议。"
        elif args.scene:
            script_context = load_script_scene(input_path, args.scene)
        else:
            script_context = input_path.read_text(encoding="utf-8").strip()
        retention_context = retention_path.read_text(encoding="utf-8").strip() if retention_path else None
        skill_context = load_skill_context(project_root, REVISION_SKILLS)
        if args.dry_run:
            revision_pack = build_revision_dry_run_output(
                request_text=request_text,
                script_context=script_context,
                skill_context=skill_context,
                retention_context=retention_context,
                platform=args.platform,
                revision_mode=args.revision_mode,
            )
        else:
            if not os.environ.get("OPENAI_API_KEY"):
                parser.error("缺少 OPENAI_API_KEY。请在环境变量或项目 .env.local 中配置。")
            revision_pack = generate_revision_pack(
                request_text=request_text,
                script_context=script_context,
                skill_context=skill_context,
                retention_context=retention_context,
                model=args.model,
                platform=args.platform,
                revision_mode=args.revision_mode,
            )
    except FileNotFoundError as exc:
        parser.error(f"找不到文件：{exc.filename}")
    except (ValueError, SceneNotFoundError) as exc:
        parser.error(str(exc))
    except AgentDependencyError as exc:
        parser.error(str(exc))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(revision_pack + "\n", encoding="utf-8")
    print(f"已写入 {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
