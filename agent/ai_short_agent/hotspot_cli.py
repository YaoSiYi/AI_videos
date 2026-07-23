from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from .agent import AgentDependencyError
from .cli import DEFAULT_MODEL, _resolve_path, find_project_root, load_dotenv_local
from .context_loader import load_skill_context
from .hotspot_agent import generate_hotspot_report
from .hotspot_prompts import build_hotspot_prompt

HOTSPOT_SKILLS = ["hotspot-topic-radar", "audience-retention-psychology", "douyin-algorithm-radar"]


def default_hotspot_output_path(project_root: Path, report_date: str | None) -> Path:
    if report_date:
        filename = f"hotspot-topic-radar-{report_date.strip()}.md"
    else:
        filename = "hotspot-topic-radar.md"
    return project_root / "outputs" / "hotspot" / filename


def build_hotspot_request_text(
    prompt: str | None,
    prompt_file: Path | None,
    topics: list[str] | None = None,
    report_date: str | None = None,
    platform: str | None = None,
    target_audience: str | None = None,
    content_lane: str | None = None,
    project_goal: str | None = None,
) -> str:
    blocks: list[str] = []
    if prompt_file is not None:
        blocks.append(prompt_file.read_text(encoding="utf-8").strip())
    elif prompt:
        blocks.append(prompt.strip())

    if topics:
        topic_lines = [f"- {topic.strip()}" for topic in topics if topic.strip()]
        if topic_lines:
            blocks.append("候选话题：\n" + "\n".join(topic_lines))

    metadata: list[str] = []
    if report_date:
        metadata.append(f"日期：{report_date.strip()}")
    if platform:
        metadata.append(f"平台：{platform.strip()}")
    if target_audience:
        metadata.append(f"目标观众：{target_audience.strip()}")
    if content_lane:
        metadata.append(f"内容赛道：{content_lane.strip()}")
    if project_goal:
        metadata.append(f"项目目标：{project_goal.strip()}")
    if metadata:
        blocks.append("\n".join(metadata))

    request_text = "\n\n".join(block for block in blocks if block)
    if not request_text:
        raise ValueError("请通过 --prompt、--prompt-file、--topic 或 --source-file 提供热点选题需求。")
    return request_text


def read_source_context(source_files: list[Path] | None) -> str:
    if not source_files:
        return "未提供来源材料。若只有候选话题，请将事实状态标注为用户提供/待核验。"

    blocks: list[str] = []
    for source_file in source_files:
        blocks.append(f"## {source_file.name}\n\n{source_file.read_text(encoding='utf-8').strip()}")
    return "\n\n".join(blocks)


def build_hotspot_dry_run_output(
    request_text: str,
    source_context: str,
    skill_context: str,
    report_date: str | None = None,
    platform: str | None = None,
    target_audience: str | None = None,
    content_lane: str | None = None,
    project_goal: str | None = None,
) -> str:
    prompt = build_hotspot_prompt(
        request_text=request_text,
        source_context=source_context,
        skill_context=skill_context,
        report_date=report_date,
        platform=platform,
        target_audience=target_audience,
        content_lane=content_lane,
        project_goal=project_goal,
    )
    return f"# 热点选题雷达本地预览\n\n未调用 OpenAI API，未外发热点来源、候选话题或项目材料。\n\n```text\n{prompt}\n```"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="生成热点/选题雷达报告。")
    parser.add_argument("--prompt", help="热点选题需求。")
    parser.add_argument("--prompt-file", help="从 Markdown/Text 文件读取热点选题需求。")
    parser.add_argument(
        "--topic",
        action="append",
        dest="topics",
        help="候选热点或选题，可重复传入。",
    )
    parser.add_argument(
        "--source-file",
        action="append",
        dest="source_files",
        help="热点来源、热榜摘录、搜索记录或人工整理材料，可重复传入。",
    )
    parser.add_argument("--report-date", help="报告日期，例如 2026-07-05。")
    parser.add_argument("--platform", default="抖音", help="目标平台，例如 抖音、快手、视频号。")
    parser.add_argument("--target-audience", help="目标观众，例如 18-35短剧用户。")
    parser.add_argument("--content-lane", help="内容赛道，例如 豫剧短剧、河南文化、AI短片。")
    parser.add_argument("--project-goal", help="项目目标，例如 生成可交给剧本Agent的选题池。")
    parser.add_argument("--output", help="输出 Markdown 文件路径。")
    parser.add_argument(
        "--model",
        default=os.environ.get("AI_SHORT_AGENT_MODEL", DEFAULT_MODEL),
        help="热点选题雷达 agent 使用的 OpenAI 模型名称。",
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
    source_files = (
        [_resolve_path(project_root, Path(source_file)) for source_file in args.source_files]
        if args.source_files
        else None
    )
    output_path = (
        _resolve_path(project_root, Path(args.output))
        if args.output
        else default_hotspot_output_path(project_root, args.report_date)
    )

    try:
        request_text = build_hotspot_request_text(
            prompt=args.prompt,
            prompt_file=prompt_file,
            topics=args.topics,
            report_date=args.report_date,
            platform=args.platform,
            target_audience=args.target_audience,
            content_lane=args.content_lane,
            project_goal=args.project_goal,
        )
        source_context = read_source_context(source_files)
        skill_context = load_skill_context(project_root, HOTSPOT_SKILLS)
        if args.dry_run:
            hotspot_report = build_hotspot_dry_run_output(
                request_text=request_text,
                source_context=source_context,
                skill_context=skill_context,
                report_date=args.report_date,
                platform=args.platform,
                target_audience=args.target_audience,
                content_lane=args.content_lane,
                project_goal=args.project_goal,
            )
        else:
            if not os.environ.get("OPENAI_API_KEY"):
                parser.error("缺少 OPENAI_API_KEY。请在环境变量或项目 .env.local 中配置。")
            hotspot_report = generate_hotspot_report(
                request_text=request_text,
                source_context=source_context,
                skill_context=skill_context,
                model=args.model,
                report_date=args.report_date,
                platform=args.platform,
                target_audience=args.target_audience,
                content_lane=args.content_lane,
                project_goal=args.project_goal,
            )
    except FileNotFoundError as exc:
        parser.error(f"找不到文件：{exc.filename}")
    except ValueError as exc:
        parser.error(str(exc))
    except AgentDependencyError as exc:
        parser.error(str(exc))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(hotspot_report + "\n", encoding="utf-8")
    print(f"已写入 {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
