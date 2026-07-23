from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from .agent import AgentDependencyError
from .cli import DEFAULT_MODEL, _resolve_path, find_project_root, load_dotenv_local
from .context_loader import load_skill_context
from .fishing_agent import generate_fishing_episode_pack
from .fishing_prompts import build_fishing_prompt

FISHING_SKILLS = ["screenplay-master", "ai-fishing-short-drama"]


def normalize_level_id(level: str) -> str:
    digits = "".join(ch for ch in str(level).strip() if ch.isdigit())
    if not digits:
        raise ValueError(f"关卡编号为空：{level!r}")
    return digits.zfill(3)


def default_fishing_output_path(project_root: Path, level: str | None) -> Path:
    if level:
        filename = f"episode-{normalize_level_id(level)}.md"
    else:
        filename = "fishing-episode-draft.md"
    return project_root / "Gofishing" / "outputs" / filename


def build_fishing_request_text(
    prompt: str | None,
    prompt_file: Path | None,
    level: str | None = None,
    target_fish: str | None = None,
    water_area: str | None = None,
) -> str:
    blocks: list[str] = []
    if prompt_file is not None:
        blocks.append(prompt_file.read_text(encoding="utf-8").strip())
    elif prompt:
        blocks.append(prompt.strip())

    metadata: list[str] = []
    if level:
        metadata.append(f"关卡：第{normalize_level_id(level)}关")
    if target_fish:
        metadata.append(f"目标鱼：{target_fish.strip()}")
    if water_area:
        metadata.append(f"水域场景：{water_area.strip()}")
    if metadata:
        blocks.append("\n".join(metadata))

    request_text = "\n\n".join(block for block in blocks if block)
    if not request_text:
        raise ValueError("请通过 --prompt、--prompt-file 或 --level 提供钓鱼短剧需求。")
    return request_text


def build_fishing_dry_run_output(
    request_text: str,
    skill_context: str,
    duration: str | None = None,
    platform: str | None = None,
    tone: str | None = None,
) -> str:
    prompt = build_fishing_prompt(
        request_text=request_text,
        skill_context=skill_context,
        duration=duration,
        platform=platform,
        tone=tone,
    )
    return f"# AI钓鱼单集生成本地预览\n\n未调用 OpenAI API，未外发需求或 skill 内容。\n\n```text\n{prompt}\n```"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="生成 AI 钓鱼闯关短剧单集脚本包。")
    parser.add_argument("--prompt", help="钓鱼短剧创作需求。")
    parser.add_argument("--prompt-file", help="从 Markdown/Text 文件读取创作需求。")
    parser.add_argument("--level", help="关卡编号，例如 001 或 2。")
    parser.add_argument("--target-fish", help="目标鱼，例如 鳄雀鳝。")
    parser.add_argument("--water-area", help="水域场景，例如 沼泽禁区。")
    parser.add_argument("--duration", help="视频时长，例如 60秒 或 90秒。")
    parser.add_argument("--platform", help="目标平台，例如 抖音、快手、B站、小红书。")
    parser.add_argument("--tone", help="风格关键词，例如 危险,紧张,轻喜剧。")
    parser.add_argument("--output", help="输出 Markdown 文件路径。")
    parser.add_argument(
        "--model",
        default=os.environ.get("AI_SHORT_AGENT_MODEL", DEFAULT_MODEL),
        help="钓鱼短剧生成 agent 使用的 OpenAI 模型名称。",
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
        else default_fishing_output_path(project_root, args.level)
    )

    try:
        request_text = build_fishing_request_text(
            prompt=args.prompt,
            prompt_file=prompt_file,
            level=args.level,
            target_fish=args.target_fish,
            water_area=args.water_area,
        )
        skill_context = load_skill_context(project_root, FISHING_SKILLS)
        if args.dry_run:
            episode_pack = build_fishing_dry_run_output(
                request_text=request_text,
                skill_context=skill_context,
                duration=args.duration,
                platform=args.platform,
                tone=args.tone,
            )
        else:
            if not os.environ.get("OPENAI_API_KEY"):
                parser.error("缺少 OPENAI_API_KEY。请在环境变量或项目 .env.local 中配置。")
            episode_pack = generate_fishing_episode_pack(
                request_text=request_text,
                skill_context=skill_context,
                model=args.model,
                duration=args.duration,
                platform=args.platform,
                tone=args.tone,
            )
    except FileNotFoundError as exc:
        parser.error(f"找不到文件：{exc.filename}")
    except ValueError as exc:
        parser.error(str(exc))
    except AgentDependencyError as exc:
        parser.error(str(exc))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(episode_pack + "\n", encoding="utf-8")
    print(f"已写入 {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
