from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from .agent import AgentDependencyError
from .cli import DEFAULT_MODEL, _resolve_path, find_project_root, load_dotenv_local
from .context_loader import SceneNotFoundError, load_script_scene, load_skill_context, normalize_scene_number
from .retention_agent import generate_retention_report
from .retention_prompts import build_retention_prompt

RETENTION_SKILLS = ["audience-retention-psychology", "douyin-algorithm-radar"]


def default_retention_output_path(project_root: Path, scene: str | None) -> Path:
    if scene:
        filename = f"scene-{normalize_scene_number(scene)}-retention-report.md"
    else:
        filename = "retention-report.md"
    return project_root / "outputs" / "retention" / filename


def build_retention_request_text(
    prompt: str | None,
    prompt_file: Path | None,
    scene: str | None = None,
    platform: str | None = None,
    target_audience: str | None = None,
) -> str:
    blocks: list[str] = []
    if prompt_file is not None:
        blocks.append(prompt_file.read_text(encoding="utf-8").strip())
    elif prompt:
        blocks.append(prompt.strip())

    metadata: list[str] = []
    if scene:
        metadata.append(f"分析场景：第{normalize_scene_number(scene)}场")
    if platform:
        metadata.append(f"平台：{platform.strip()}")
    if target_audience:
        metadata.append(f"目标受众：{target_audience.strip()}")
    if metadata:
        blocks.append("\n".join(metadata))

    request_text = "\n\n".join(block for block in blocks if block)
    if not request_text:
        raise ValueError("请通过 --prompt、--prompt-file 或 --scene 提供留存分析需求。")
    return request_text


def build_retention_dry_run_output(
    request_text: str,
    script_context: str,
    skill_context: str,
    platform: str | None = None,
    target_audience: str | None = None,
    goal: str | None = None,
) -> str:
    prompt = build_retention_prompt(
        request_text=request_text,
        script_context=script_context,
        skill_context=skill_context,
        platform=platform,
        target_audience=target_audience,
        goal=goal,
    )
    return f"# 留存策略本地预览\n\n未调用 OpenAI API，未外发剧本或 skill 内容。\n\n```text\n{prompt}\n```"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="生成观众心理留存与抖音平台适配诊断报告。")
    parser.add_argument("--prompt", help="留存分析需求。")
    parser.add_argument("--prompt-file", help="从 Markdown/Text 文件读取留存分析需求。")
    parser.add_argument("--input", help="剧本或场景 Markdown 文件路径。")
    parser.add_argument("--scene", help="场景编号，例如 04 或 4。传入后会从 --input 中抽取对应分场。")
    parser.add_argument("--platform", default="抖音", help="目标平台，例如 抖音、快手、视频号。")
    parser.add_argument("--target-audience", help="目标受众，例如 18-35短剧用户。")
    parser.add_argument("--goal", help="优化目标，例如 完播、评论、转发、搜索长尾。")
    parser.add_argument("--output", help="输出 Markdown 文件路径。")
    parser.add_argument(
        "--model",
        default=os.environ.get("AI_SHORT_AGENT_MODEL", DEFAULT_MODEL),
        help="留存策略 agent 使用的 OpenAI 模型名称。",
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
    output_path = (
        _resolve_path(project_root, Path(args.output))
        if args.output
        else default_retention_output_path(project_root, args.scene)
    )

    try:
        request_text = build_retention_request_text(
            prompt=args.prompt,
            prompt_file=prompt_file,
            scene=args.scene,
            platform=args.platform,
            target_audience=args.target_audience,
        )
        if input_path is None:
            script_context = "未提供剧本文本。请基于分析需求给出选题/结构层面的留存建议。"
        elif args.scene:
            script_context = load_script_scene(input_path, args.scene)
        else:
            script_context = input_path.read_text(encoding="utf-8").strip()
        skill_context = load_skill_context(project_root, RETENTION_SKILLS)
        if args.dry_run:
            report = build_retention_dry_run_output(
                request_text=request_text,
                script_context=script_context,
                skill_context=skill_context,
                platform=args.platform,
                target_audience=args.target_audience,
                goal=args.goal,
            )
        else:
            if not os.environ.get("OPENAI_API_KEY"):
                parser.error("缺少 OPENAI_API_KEY。请在环境变量或项目 .env.local 中配置。")
            report = generate_retention_report(
                request_text=request_text,
                script_context=script_context,
                skill_context=skill_context,
                model=args.model,
                platform=args.platform,
                target_audience=args.target_audience,
                goal=args.goal,
            )
    except FileNotFoundError as exc:
        parser.error(f"找不到文件：{exc.filename}")
    except (ValueError, SceneNotFoundError) as exc:
        parser.error(str(exc))
    except AgentDependencyError as exc:
        parser.error(str(exc))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(report + "\n", encoding="utf-8")
    print(f"已写入 {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
