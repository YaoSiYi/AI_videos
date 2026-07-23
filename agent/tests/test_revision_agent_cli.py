import tempfile
import unittest
from pathlib import Path

from ai_short_agent.revision_agent import generate_revision_pack
from ai_short_agent.revision_cli import (
    REVISION_SKILLS,
    build_revision_dry_run_output,
    build_revision_request_text,
    default_revision_output_path,
)
from ai_short_agent.revision_prompts import (
    build_revision_prompt,
    revision_instructions,
)


class RevisionAgentCliTests(unittest.TestCase):
    def test_revision_prompt_contains_script_notes_and_required_sections(self):
        prompt = build_revision_prompt(
            request_text="审校第04场戏台欢迎戏",
            script_context="玉铃唱河南腔，不唱投降",
            skill_context="审校规则",
            retention_context="3秒Hook偏弱",
            platform="抖音",
            revision_mode="精修",
        )

        self.assertIn("审校第04场戏台欢迎戏", prompt)
        self.assertIn("玉铃唱河南腔", prompt)
        self.assertIn("审校规则", prompt)
        self.assertIn("3秒Hook偏弱", prompt)
        self.assertIn("抖音", prompt)
        self.assertIn("剧情逻辑审校", prompt)
        self.assertIn("改写稿", prompt)

    def test_revision_instructions_define_editor_boundary(self):
        instructions = revision_instructions()

        self.assertIn("screenplay-revision-editor", instructions)
        self.assertIn("剧本审校", instructions)
        self.assertIn("不另起新故事", instructions)
        self.assertIn("Markdown", instructions)

    def test_generate_revision_pack_uses_injected_runner(self):
        def fake_runner(prompt, instructions, model):
            self.assertIn("第04场", prompt)
            self.assertIn("screenplay-revision-editor", instructions)
            self.assertEqual(model, "test-model")
            return "审校改稿包"

        result = generate_revision_pack(
            request_text="第04场",
            script_context="剧本文本",
            skill_context="Skill",
            model="test-model",
            runner=fake_runner,
        )

        self.assertEqual(result, "审校改稿包")

    def test_default_revision_output_path_uses_scene_when_present(self):
        path = default_revision_output_path(Path("/project"), "4")

        self.assertEqual(path, Path("/project/docs/generated/scene-04-revision-pack.md"))

    def test_default_revision_output_path_uses_general_pack_without_scene(self):
        path = default_revision_output_path(Path("/project"), None)

        self.assertEqual(path, Path("/project/docs/generated/revision-pack.md"))

    def test_build_revision_request_text_combines_prompt_file_and_scene(self):
        with tempfile.TemporaryDirectory() as tmp:
            prompt_file = Path(tmp) / "request.md"
            prompt_file.write_text("文件里的审校需求", encoding="utf-8")

            result = build_revision_request_text(
                prompt="命令行需求",
                prompt_file=prompt_file,
                scene="04",
                platform="抖音",
                revision_mode="精修",
            )

        self.assertIn("文件里的审校需求", result)
        self.assertIn("第04场", result)
        self.assertIn("抖音", result)
        self.assertIn("精修", result)
        self.assertNotIn("命令行需求", result)

    def test_build_revision_dry_run_output_does_not_call_api(self):
        output = build_revision_dry_run_output(
            request_text="检查人物动机",
            script_context="剧本",
            skill_context="规则",
            retention_context="留存报告",
            platform="抖音",
            revision_mode="精修",
        )

        self.assertIn("# 剧本审校改稿本地预览", output)
        self.assertIn("未调用 OpenAI API", output)
        self.assertIn("检查人物动机", output)
        self.assertIn("剧本", output)
        self.assertIn("留存报告", output)

    def test_revision_skill_list_loads_editor_related_rules(self):
        self.assertEqual(
            REVISION_SKILLS,
            ["screenplay-revision-editor", "screenplay-master", "yuju-opera-style"],
        )


if __name__ == "__main__":
    unittest.main()
