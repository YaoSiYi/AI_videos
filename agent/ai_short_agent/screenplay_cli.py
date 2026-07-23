from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from .agent import AgentDependencyError
from .cli import DEFAULT_MODEL, _resolve_path, find_project_root, load_dotenv_local
from .context_loader import load_skill_context
from .screenplay_agent import generate_screenplay_pack
from .screenplay_prompts import build_screenplay_prompt

SCREENPLAY_SKILLS = ["screenplay-master"]


def default_screenplay_output_path(project_root: Path) -> Path:
    return project_root / "docs" / "generated" / "screenplay-draft.md"


def read_request_text(prompt: str | None, prompt_file: Path | None) -> str:
    if prompt_file is not None:
        return prompt_file.read_text(encoding="utf-8").strip()
    if prompt:
        return prompt.strip()
    raise ValueError("请通过 --prompt 或 --prompt-file 提供剧本创作需求。")


def build_screenplay_dry_run_output(
    request_text: str,
    skill_context: str,
    mode: str | None = None,
    platform: str | None = None,
    deliverable: str | None = None,
) -> str:
    prompt = build_screenplay_prompt(
        request_text=request_text,
        skill_context=skill_context,
        mode=mode,
        platform=platform,
        deliverable=deliverable,
    )
    return f"# 剧本生成本地预览\n\n未调用 OpenAI API，未外发需求或 skill 内容。\n\n```text\n{prompt}\n```"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="生成中文微短剧剧本草案。")
    parser.add_argument("--prompt", help="剧本创作需求。")
    parser.add_argument("--prompt-file", help="从 Markdown/Text 文件读取剧本创作需求。")
    parser.add_argument("--mode", help="剧本模式，例如 极速、弧光、长剧。")
    parser.add_argument("--platform", help="目标平台，例如 抖音、快手、微信小程序。")
    parser.add_argument("--deliverable", help="交付物，例如 人设卡、大纲、单集剧本、分集大纲。")
    parser.add_argument("--output", help="输出 Markdown 文件路径。")
    parser.add_argument(
        "--model",
        default=os.environ.get("AI_SHORT_AGENT_MODEL", DEFAULT_MODEL),
        help="剧本生成 agent 使用的 OpenAI 模型名称。",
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
    output_path = (
        _resolve_path(project_root, Path(args.output))
        if args.output
        else default_screenplay_output_path(project_root)
    )

    try:
        request_text = read_request_text(args.prompt, prompt_file)
        skill_context = load_skill_context(project_root, SCREENPLAY_SKILLS)
        if args.dry_run:
            screenplay_pack = build_screenplay_dry_run_output(
                request_text=request_text,
                skill_context=skill_context,
                mode=args.mode,
                platform=args.platform,
                deliverable=args.deliverable,
            )
        else:
            if not os.environ.get("OPENAI_API_KEY"):
                parser.error("缺少 OPENAI_API_KEY。请在环境变量或项目 .env.local 中配置。")
            screenplay_pack = generate_screenplay_pack(
                request_text=request_text,
                skill_context=skill_context,
                model=args.model,
                mode=args.mode,
                platform=args.platform,
                deliverable=args.deliverable,
            )
    except FileNotFoundError as exc:
        parser.error(f"找不到文件：{exc.filename}")
    except ValueError as exc:
        parser.error(str(exc))
    except AgentDependencyError as exc:
        parser.error(str(exc))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(screenplay_pack + "\n", encoding="utf-8")
    print(f"已写入 {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
