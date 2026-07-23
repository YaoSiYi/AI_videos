import tempfile
import unittest
from pathlib import Path

from ai_short_agent.agent import generate_director_pack
from ai_short_agent.cli import (
    _resolve_path,
    build_dry_run_output,
    default_output_path,
    load_dotenv_local,
)


class AgentCliTests(unittest.TestCase):
    def test_generate_director_pack_uses_injected_runner(self):
        def fake_runner(prompt, instructions, model):
            self.assertIn("第 04 场", prompt)
            self.assertIn("Markdown", instructions)
            self.assertEqual(model, "test-model")
            return "导演包"

        result = generate_director_pack(
            "04",
            "## 04. Stage\nBody",
            "Skill",
            "test-model",
            runner=fake_runner,
        )

        self.assertEqual(result, "导演包")

    def test_default_output_path_uses_scene_number(self):
        path = default_output_path(Path("/project"), "4")

        self.assertEqual(path, Path("/project/outputs/scene-04-director-pack.md"))

    def test_load_dotenv_local_sets_key_without_returning_secret(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            env = {}
            (root / ".env.local").write_text(
                "OPENAI_API_KEY=secret-value\n",
                encoding="utf-8",
            )

            loaded = load_dotenv_local(root, env=env)

        self.assertTrue(loaded)
        self.assertEqual(env["OPENAI_API_KEY"], "secret-value")

    def test_build_dry_run_output_contains_prompt_without_running_agent(self):
        output = build_dry_run_output("04", "## 04. Stage\nBody", "Skill")

        self.assertIn("# 本地预览", output)
        self.assertIn("第 04 场", output)
        self.assertIn("Body", output)
        self.assertIn("Skill", output)

    def test_resolve_path_prefers_existing_cwd_relative_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            workdir = root / "agent"
            docs = root / "docs"
            workdir.mkdir()
            docs.mkdir()
            script = docs / "script.md"
            script.write_text("body", encoding="utf-8")

            resolved = _resolve_path(root, Path("../docs/script.md"), cwd=workdir)

        self.assertEqual(resolved, script.resolve())

    def test_resolve_path_keeps_parent_relative_output_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            workdir = root / "agent"
            workdir.mkdir()

            resolved = _resolve_path(root, Path("../outputs/file.md"), cwd=workdir)

        self.assertEqual(resolved, (root / "outputs" / "file.md").resolve())


if __name__ == "__main__":
    unittest.main()
