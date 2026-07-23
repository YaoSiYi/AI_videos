from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path
from typing import MutableMapping

from .agent import AgentDependencyError, generate_director_pack
from .context_loader import (
    SceneNotFoundError,
    load_script_scene,
    load_skill_context,
    normalize_scene_number,
)
from .prompts import build_director_prompt

DEFAULT_SCRIPT = Path("docs/山河听见_完整剧本正文_v1.md")
DEFAULT_MODEL = "gpt-5.4-mini"
DEFAULT_SKILLS = ["yuju-opera-style", "action-line-sketch"]


def default_output_path(project_root: Path, scene: str) -> Path:
    return project_root / "outputs" / f"scene-{normalize_scene_number(scene)}-director-pack.md"


def load_dotenv_local(
    project_root: Path,
    env: MutableMapping[str, str] | None = None,
) -> bool:
    target_env = env if env is not None else os.environ
    env_path = project_root / ".env.local"
    if not env_path.exists():
        return False

    loaded = False
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and value and key not in target_env:
            target_env[key] = value
            loaded = True
    return loaded


def find_project_root(start: Path | None = None) -> Path:
    current = (start or Path.cwd()).resolve()
    candidates = [current, *current.parents]
    for candidate in candidates:
        if (candidate / "skills").exists() and (candidate / "docs").exists():
            return candidate
    if current.name == "agent" and (current.parent / "skills").exists():
        return current.parent
    return current


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="生成 AI 短片导演包。")
    parser.add_argument("--scene", required=True, help="场景编号，例如 04 或 4。")
    parser.add_argument(
        "--input",
        default=str(DEFAULT_SCRIPT),
        help="Markdown 剧本文档路径。默认读取《山河听见》完整剧本。",
    )
    parser.add_argument("--output", help="输出 Markdown 文件路径。")
    parser.add_argument(
        "--model",
        default=os.environ.get("AI_SHORT_AGENT_MODEL", DEFAULT_MODEL),
        help="导演 agent 使用的 OpenAI 模型名称。",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="只写出本地组装好的提示词，不调用 OpenAI API。",
    )
    return parser


def build_dry_run_output(scene_number: str, scene_markdown: str, skill_context: str) -> str:
    prompt = build_director_prompt(scene_number, scene_markdown, skill_context)
    return f"# 本地预览\n\n未调用 OpenAI API，未外发剧本或 skill 内容。\n\n```text\n{prompt}\n```"


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    project_root = find_project_root()
    load_dotenv_local(project_root)

    script_path = _resolve_path(project_root, Path(args.input))
    output_path = _resolve_path(project_root, Path(args.output)) if args.output else default_output_path(project_root, args.scene)

    try:
        scene_markdown = load_script_scene(script_path, args.scene)
        skill_context = load_skill_context(project_root, DEFAULT_SKILLS)
        scene_number = normalize_scene_number(args.scene)
        if args.dry_run:
            director_pack = build_dry_run_output(scene_number, scene_markdown, skill_context)
        else:
            if not os.environ.get("OPENAI_API_KEY"):
                parser.error("缺少 OPENAI_API_KEY。请在环境变量或项目 .env.local 中配置。")
            director_pack = generate_director_pack(
                scene_number,
                scene_markdown,
                skill_context,
                args.model,
            )
    except FileNotFoundError as exc:
        parser.error(f"找不到文件：{exc.filename}")
    except SceneNotFoundError as exc:
        parser.error(str(exc))
    except AgentDependencyError as exc:
        parser.error(str(exc))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(director_pack + "\n", encoding="utf-8")
    print(f"已写入 {output_path}")
    return 0


def _resolve_path(project_root: Path, path: Path, cwd: Path | None = None) -> Path:
    if path.is_absolute():
        return path
    current_dir = (cwd or Path.cwd()).resolve()
    cwd_relative = (current_dir / path).resolve()
    if path.parts and path.parts[0] == "..":
        return cwd_relative
    if cwd_relative.exists():
        return cwd_relative
    return (project_root / path).resolve()


if __name__ == "__main__":
    sys.exit(main())
