import tempfile
import unittest
from pathlib import Path

from ai_short_agent.color_style_agent import generate_color_style_card
from ai_short_agent.color_style_cli import (
    COLOR_STYLE_SKILLS,
    build_color_style_dry_run_output,
    build_color_style_request_text,
    default_color_style_output_path,
)
from ai_short_agent.color_style_prompts import (
    build_color_style_prompt,
    color_style_instructions,
)


class ColorStyleAgentCliTests(unittest.TestCase):
    def test_color_style_prompt_contains_context_and_required_sections(self):
        prompt = build_color_style_prompt(
            request_text="为《山河听见》生成专属色卡",
            script_context="红枪穗、水袖、破戏台、黑屏、雪原、现代戏台",
            visual_context="角色设定：玉铃红衣，阿生武生长枪",
            skill_context="色彩规则",
            platform="抖音",
            target_use="AI视频/分镜/海报/发布封面",
            style_goal="克制悲壮、河南豫剧、电影感",
            scene="04",
        )

        self.assertIn("为《山河听见》生成专属色卡", prompt)
        self.assertIn("红枪穗", prompt)
        self.assertIn("玉铃红衣", prompt)
        self.assertIn("抖音", prompt)
        self.assertIn("AI视频/分镜/海报/发布封面", prompt)
        self.assertIn("克制悲壮", prompt)
        self.assertIn("人性情绪切入", prompt)
        self.assertIn("剧本专属色卡", prompt)
        self.assertIn("场景色彩弧线", prompt)
        self.assertIn("禁用色", prompt)
        self.assertIn("AI视觉提示词", prompt)

    def test_color_style_instructions_define_aesthetic_boundary(self):
        instructions = color_style_instructions()

        self.assertIn("script-color-style-card", instructions)
        self.assertIn("顶级审美大师", instructions)
        self.assertIn("顶级设计师", instructions)
        self.assertIn("不改变剧情", instructions)
        self.assertIn("Markdown", instructions)

    def test_generate_color_style_card_uses_injected_runner(self):
        def fake_runner(prompt, instructions, model):
            self.assertIn("第04场", prompt)
            self.assertIn("script-color-style-card", instructions)
            self.assertEqual(model, "test-model")
            return "色卡方案"

        result = generate_color_style_card(
            request_text="第04场",
            script_context="剧本文本",
            visual_context="视觉参考",
            skill_context="Skill",
            model="test-model",
            runner=fake_runner,
        )

        self.assertEqual(result, "色卡方案")

    def test_default_color_style_output_path_uses_scene_when_present(self):
        path = default_color_style_output_path(Path("/project"), "4")

        self.assertEqual(path, Path("/project/outputs/color-style/scene-04-color-style-card.md"))

    def test_default_color_style_output_path_uses_general_card_without_scene(self):
        path = default_color_style_output_path(Path("/project"), None)

        self.assertEqual(path, Path("/project/outputs/color-style/color-style-card.md"))

    def test_build_color_style_request_text_combines_prompt_file_and_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            prompt_file = Path(tmp) / "request.md"
            prompt_file.write_text("文件里的色卡需求", encoding="utf-8")

            result = build_color_style_request_text(
                prompt="命令行需求",
                prompt_file=prompt_file,
                scene="04",
                platform="抖音",
                target_use="AI视频",
                style_goal="克制悲壮",
            )

        self.assertIn("文件里的色卡需求", result)
        self.assertIn("第04场", result)
        self.assertIn("抖音", result)
        self.assertIn("AI视频", result)
        self.assertIn("克制悲壮", result)
        self.assertNotIn("命令行需求", result)

    def test_build_color_style_dry_run_output_does_not_call_api(self):
        output = build_color_style_dry_run_output(
            request_text="生成色卡",
            script_context="剧本",
            visual_context="视觉参考",
            skill_context="规则",
            platform="抖音",
            target_use="AI视频",
            style_goal="克制悲壮",
            scene="04",
        )

        self.assertIn("# 色调美术风格色卡本地预览", output)
        self.assertIn("未调用 OpenAI API", output)
        self.assertIn("生成色卡", output)
        self.assertIn("视觉参考", output)

    def test_color_style_skill_list_loads_visual_and_yuju_rules(self):
        self.assertEqual(
            COLOR_STYLE_SKILLS,
            [
                "script-color-style-card",
                "yuju-opera-style",
                "visual-storyboard-prompter",
                "visual-consistency-keeper",
            ],
        )


if __name__ == "__main__":
    unittest.main()
