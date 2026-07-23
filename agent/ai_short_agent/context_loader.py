from __future__ import annotations

import re
from pathlib import Path
from typing import Sequence


class SceneNotFoundError(ValueError):
    """Raised when a numbered Markdown scene cannot be found."""


def normalize_scene_number(scene: str) -> str:
    digits = "".join(ch for ch in str(scene).strip() if ch.isdigit())
    if not digits:
        raise SceneNotFoundError(f"场景编号为空：{scene!r}")
    return digits.zfill(2)


def extract_scene(markdown: str, scene: str) -> str:
    scene_number = normalize_scene_number(scene)
    heading_pattern = re.compile(r"(?m)^##\s+(\d{1,2})[.\s].*$")
    matches = list(heading_pattern.finditer(markdown))

    for index, match in enumerate(matches):
        if normalize_scene_number(match.group(1)) != scene_number:
            continue
        start = match.start()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(markdown)
        return markdown[start:end].strip()

    raise SceneNotFoundError(f"未在剧本中找到第 {scene_number} 场。")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_script_scene(script_path: Path, scene: str) -> str:
    return extract_scene(read_text(script_path), scene)


def load_skill_context(project_root: Path, skill_names: Sequence[str]) -> str:
    blocks: list[str] = []
    skills_root = project_root / "skills"

    for skill_name in skill_names:
        skill_dir = skills_root / skill_name
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.exists():
            continue
        blocks.append(_format_file_block(skill_name, skill_md, read_text(skill_md)))

        refs_dir = skill_dir / "references"
        if refs_dir.exists():
            for ref_path in sorted(refs_dir.glob("*.md")):
                blocks.append(_format_file_block(skill_name, ref_path, read_text(ref_path)))

    return "\n\n".join(blocks)


def _format_file_block(skill_name: str, path: Path, content: str) -> str:
    relative_parts = path.parts[path.parts.index(skill_name) :]
    relative_path = "/".join(relative_parts)
    return f"## {relative_path}\n\n{content.strip()}"
