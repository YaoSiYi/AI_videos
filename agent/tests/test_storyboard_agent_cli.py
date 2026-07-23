import tempfile
import unittest
from pathlib import Path

from ai_short_agent.storyboard_agent import generate_storyboard_pack
from ai_short_agent.storyboard_cli import (
    STORYBOARD_SKILLS,
    build_storyboard_dry_run_output,
    build_storyboard_request_text,
    default_storyboard_output_path,
)
from ai_short_agent.storyboard_prompts import (
    build_storyboard_prompt,
    storyboard_instructions,
)


class StoryboardAgentCliTests(unittest.TestCase):
    def test_storyboard_prompt_contains_context_tool_and_required_sections(self):
        prompt = build_storyboard_prompt(
            request_text="为第04场生成AI视频分镜",
            script_context="玉铃登台，水袖一展",
            director_context="近景，低角度，锣鼓骤停",
            skill_context="视觉提示词规则",
            target_tool="可灵",
            aspect_ratio="9:16",
            visual_style="抗战时期豫剧舞台电影感",
        )

        self.assertIn("为第04场生成AI视频分镜", prompt)
        self.assertIn("玉铃登台", prompt)
        self.assertIn("近景，低角度", prompt)
        self.assertIn("视觉提示词规则", prompt)
        self.assertIn("可灵", prompt)
        self.assertIn("9:16", prompt)
        self.assertIn("镜头表", prompt)
        self.assertIn("英文视觉提示词", prompt)
        self.assertIn("负面提示词", prompt)

    def test_storyboard_instructions_define_visual_production_boundary(self):
        instructions = storyboard_instructions()

        self.assertIn("visual-storyboard-prompter", instructions)
        self.assertIn("分镜", instructions)
        self.assertIn("不改写剧情", instructions)
        self.assertIn("Markdown", instructions)

    def test_generate_storyboard_pack_uses_injected_runner(self):
        def fake_runner(prompt, instructions, model):
            self.assertIn("第04场", prompt)
            self.assertIn("visual-storyboard-prompter", instructions)
            self.assertEqual(model, "test-model")
            return "分镜提示词包"

        result = generate_storyboard_pack(
            request_text="第04场",
            script_context="剧本文本",
            director_context="导演包",
            skill_context="Skill",
            model="test-model",
            runner=fake_runner,
        )

        self.assertEqual(result, "分镜提示词包")

    def test_default_storyboard_output_path_uses_scene_when_present(self):
        path = default_storyboard_output_path(Path("/project"), "4")

        self.assertEqual(path, Path("/project/outputs/storyboard/scene-04-storyboard-pack.md"))

    def test_default_storyboard_output_path_uses_general_pack_without_scene(self):
        path = default_storyboard_output_path(Path("/project"), None)

        self.assertEqual(path, Path("/project/outputs/storyboard/storyboard-pack.md"))

    def test_build_storyboard_request_text_combines_prompt_file_and_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            prompt_file = Path(tmp) / "request.md"
            prompt_file.write_text("文件里的分镜需求", encoding="utf-8")

            result = build_storyboard_request_text(
                prompt="命令行需求",
                prompt_file=prompt_file,
                scene="04",
                target_tool="即梦",
                aspect_ratio="9:16",
            )

        self.assertIn("文件里的分镜需求", result)
        self.assertIn("第04场", result)
        self.assertIn("即梦", result)
        self.assertIn("9:16", result)
        self.assertNotIn("命令行需求", result)

    def test_build_storyboard_dry_run_output_does_not_call_api(self):
        output = build_storyboard_dry_run_output(
            request_text="生成分镜",
            script_context="剧本",
            director_context="导演包",
            skill_context="规则",
            target_tool="可灵",
            aspect_ratio="9:16",
            visual_style="电影感",
        )

        self.assertIn("# 分镜视觉提示词本地预览", output)
        self.assertIn("未调用 OpenAI API", output)
        self.assertIn("生成分镜", output)
        self.assertIn("导演包", output)
        self.assertIn("可灵", output)

    def test_storyboard_skill_list_loads_visual_action_and_yuju_rules(self):
        self.assertEqual(
            STORYBOARD_SKILLS,
            ["visual-storyboard-prompter", "action-line-sketch", "yuju-opera-style"],
        )


if __name__ == "__main__":
    unittest.main()
