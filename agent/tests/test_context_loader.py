import tempfile
import unittest
from pathlib import Path

from ai_short_agent.context_loader import (
    SceneNotFoundError,
    extract_scene,
    load_skill_context,
)


class ContextLoaderTests(unittest.TestCase):
    def test_extract_scene_returns_only_requested_numbered_section(self):
        script = "# Title\n\n## 03. Door\nA\n\n## 04. Stage\nB\n\nMore B\n\n## 05. After\nC\n"

        scene = extract_scene(script, "04")

        self.assertIn("## 04. Stage", scene)
        self.assertIn("More B", scene)
        self.assertNotIn("## 03. Door", scene)
        self.assertNotIn("## 05. After", scene)

    def test_extract_scene_accepts_unpadded_scene_number(self):
        script = "## 04. Stage\nB\n"

        scene = extract_scene(script, "4")

        self.assertIn("## 04. Stage", scene)

    def test_extract_scene_raises_clear_error_for_missing_scene(self):
        with self.assertRaises(SceneNotFoundError) as raised:
            extract_scene("## 01. Opening\nBody\n", "04")

        self.assertIn("04", str(raised.exception))

    def test_load_skill_context_reads_requested_skill_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill = root / "skills" / "demo-skill"
            refs = skill / "references"
            refs.mkdir(parents=True)
            (skill / "SKILL.md").write_text("# Demo\nMain rules", encoding="utf-8")
            (refs / "one.md").write_text("# One\nReference", encoding="utf-8")

            context = load_skill_context(root, ["demo-skill"])

        self.assertIn("demo-skill/SKILL.md", context)
        self.assertIn("Main rules", context)
        self.assertIn("references/one.md", context)
        self.assertIn("Reference", context)


if __name__ == "__main__":
    unittest.main()
