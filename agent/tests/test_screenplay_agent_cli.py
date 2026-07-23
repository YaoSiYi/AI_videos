import tempfile
import unittest
from pathlib import Path

from ai_short_agent.screenplay_agent import generate_screenplay_pack
from ai_short_agent.screenplay_cli import (
    build_screenplay_dry_run_output,
    default_screenplay_output_path,
    read_request_text,
)
from ai_short_agent.screenplay_prompts import (
    build_screenplay_prompt,
    screenplay_instructions,
)


class ScreenplayAgentCliTests(unittest.TestCase):
    def test_screenplay_prompt_contains_request_skill_and_delivery_shape(self):
        prompt = build_screenplay_prompt(
            request_text="写一个河南豫剧题材1分钟短剧",
            skill_context="短剧规则",
            mode="极速",
            platform="抖音",
            deliverable="单集剧本",
        )

        self.assertIn("写一个河南豫剧题材1分钟短剧", prompt)
        self.assertIn("短剧规则", prompt)
        self.assertIn("极速", prompt)
        self.assertIn("抖音", prompt)
        self.assertIn("单集剧本", prompt)

    def test_screenplay_instructions_define_collaboration_boundary(self):
        instructions = screenplay_instructions()

        self.assertIn("screenplay-master", instructions)
        self.assertIn("导演 agent", instructions)
        self.assertIn("Markdown", instructions)

    def test_generate_screenplay_pack_uses_injected_runner(self):
        def fake_runner(prompt, instructions, model):
            self.assertIn("短剧需求", prompt)
            self.assertIn("screenplay-master", instructions)
            self.assertEqual(model, "test-model")
            return "剧本草案"

        result = generate_screenplay_pack(
            request_text="短剧需求",
            skill_context="Skill",
            model="test-model",
            runner=fake_runner,
        )

        self.assertEqual(result, "剧本草案")

    def test_default_screenplay_output_path_targets_generated_docs(self):
        path = default_screenplay_output_path(Path("/project"))

        self.assertEqual(path, Path("/project/docs/generated/screenplay-draft.md"))

    def test_read_request_text_prefers_prompt_file_when_given(self):
        with tempfile.TemporaryDirectory() as tmp:
            prompt_file = Path(tmp) / "prompt.md"
            prompt_file.write_text("文件里的需求", encoding="utf-8")

            result = read_request_text("命令行需求", prompt_file)

        self.assertEqual(result, "文件里的需求")

    def test_build_screenplay_dry_run_output_does_not_call_api(self):
        output = build_screenplay_dry_run_output(
            request_text="写一集",
            skill_context="规则",
            mode="极速",
            platform="抖音",
            deliverable="单集剧本",
        )

        self.assertIn("# 剧本生成本地预览", output)
        self.assertIn("未调用 OpenAI API", output)
        self.assertIn("写一集", output)
        self.assertIn("规则", output)


if __name__ == "__main__":
    unittest.main()
