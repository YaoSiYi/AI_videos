import tempfile
import unittest
from pathlib import Path

from ai_short_agent.fishing_agent import generate_fishing_episode_pack
from ai_short_agent.fishing_cli import (
    FISHING_SKILLS,
    build_fishing_dry_run_output,
    build_fishing_request_text,
    default_fishing_output_path,
)
from ai_short_agent.fishing_prompts import (
    build_fishing_prompt,
    fishing_instructions,
)


class FishingAgentCliTests(unittest.TestCase):
    def test_fishing_prompt_contains_request_skill_and_episode_pack_shape(self):
        prompt = build_fishing_prompt(
            request_text="生成第002关，目标鱼鳄雀鳝",
            skill_context="钓鱼世界观规则",
            duration="60秒",
            platform="抖音",
            tone="危险,紧张,轻喜剧",
        )

        self.assertIn("生成第002关，目标鱼鳄雀鳝", prompt)
        self.assertIn("钓鱼世界观规则", prompt)
        self.assertIn("60秒", prompt)
        self.assertIn("抖音", prompt)
        self.assertIn("危险,紧张,轻喜剧", prompt)
        self.assertIn("标题", prompt)
        self.assertIn("AI视频提示词", prompt)
        self.assertIn("钓鱼知识复盘", prompt)

    def test_fishing_instructions_define_domain_boundaries(self):
        instructions = fishing_instructions()

        self.assertIn("ai-fishing-short-drama", instructions)
        self.assertIn("万水竿", instructions)
        self.assertIn("Markdown", instructions)
        self.assertIn("非法捕捞", instructions)

    def test_generate_fishing_episode_pack_uses_injected_runner(self):
        def fake_runner(prompt, instructions, model):
            self.assertIn("第003关", prompt)
            self.assertIn("ai-fishing-short-drama", instructions)
            self.assertEqual(model, "test-model")
            return "钓鱼单集脚本包"

        result = generate_fishing_episode_pack(
            request_text="生成第003关",
            skill_context="Skill",
            model="test-model",
            runner=fake_runner,
        )

        self.assertEqual(result, "钓鱼单集脚本包")

    def test_default_fishing_output_path_uses_level_when_present(self):
        path = default_fishing_output_path(Path("/project"), "2")

        self.assertEqual(path, Path("/project/Gofishing/outputs/episode-002.md"))

    def test_default_fishing_output_path_uses_draft_without_level(self):
        path = default_fishing_output_path(Path("/project"), None)

        self.assertEqual(path, Path("/project/Gofishing/outputs/fishing-episode-draft.md"))

    def test_build_fishing_request_text_prefers_prompt_file_when_given(self):
        with tempfile.TemporaryDirectory() as tmp:
            prompt_file = Path(tmp) / "prompt.md"
            prompt_file.write_text("文件里的钓鱼需求", encoding="utf-8")

            result = build_fishing_request_text(
                prompt="命令行需求",
                prompt_file=prompt_file,
                level="003",
                target_fish="鳄雀鳝",
                water_area="沼泽禁区",
            )

        self.assertIn("文件里的钓鱼需求", result)
        self.assertIn("第003关", result)
        self.assertIn("鳄雀鳝", result)
        self.assertIn("沼泽禁区", result)
        self.assertNotIn("命令行需求", result)

    def test_build_fishing_dry_run_output_does_not_call_api(self):
        output = build_fishing_dry_run_output(
            request_text="生成第001关",
            skill_context="钓鱼规则",
            duration="90秒",
            platform="快手",
            tone="轻喜剧",
        )

        self.assertIn("# AI钓鱼单集生成本地预览", output)
        self.assertIn("未调用 OpenAI API", output)
        self.assertIn("生成第001关", output)
        self.assertIn("钓鱼规则", output)

    def test_fishing_skill_list_loads_screenplay_and_fishing_rules(self):
        self.assertEqual(FISHING_SKILLS, ["screenplay-master", "ai-fishing-short-drama"])


if __name__ == "__main__":
    unittest.main()
