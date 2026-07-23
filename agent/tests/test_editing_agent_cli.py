import tempfile
import unittest
from pathlib import Path

from ai_short_agent.editing_agent import generate_editing_pack
from ai_short_agent.editing_cli import (
    EDITING_SKILLS,
    build_editing_dry_run_output,
    build_editing_request_text,
    default_editing_output_path,
)
from ai_short_agent.editing_prompts import (
    build_editing_prompt,
    editing_instructions,
)


class EditingAgentCliTests(unittest.TestCase):
    def test_editing_prompt_contains_context_and_required_sections(self):
        prompt = build_editing_prompt(
            request_text="为第04场做抖音剪辑节奏",
            script_context="玉铃唱河南腔，不唱投降",
            storyboard_context="S04-001 低角度推进 3秒",
            audio_context="梆子停半拍，锣鼓由喜转烈",
            retention_context="3秒Hook强，15秒留存点需要反转",
            skill_context="剪辑节奏规则",
            platform="抖音",
            duration="60秒",
            pace_style="紧凑悲壮",
        )

        self.assertIn("为第04场做抖音剪辑节奏", prompt)
        self.assertIn("玉铃唱河南腔", prompt)
        self.assertIn("S04-001", prompt)
        self.assertIn("梆子停半拍", prompt)
        self.assertIn("15秒留存点", prompt)
        self.assertIn("抖音", prompt)
        self.assertIn("60秒", prompt)
        self.assertIn("剪辑时间线", prompt)
        self.assertIn("卡点设计", prompt)
        self.assertIn("字幕节奏", prompt)

    def test_editing_instructions_define_cutting_boundary(self):
        instructions = editing_instructions()

        self.assertIn("short-video-editing-rhythm", instructions)
        self.assertIn("剪辑节奏", instructions)
        self.assertIn("不改写剧情", instructions)
        self.assertIn("Markdown", instructions)

    def test_generate_editing_pack_uses_injected_runner(self):
        def fake_runner(prompt, instructions, model):
            self.assertIn("第04场", prompt)
            self.assertIn("short-video-editing-rhythm", instructions)
            self.assertEqual(model, "test-model")
            return "剪辑节奏包"

        result = generate_editing_pack(
            request_text="第04场",
            script_context="剧本文本",
            storyboard_context="分镜包",
            audio_context="音频包",
            retention_context="留存报告",
            skill_context="Skill",
            model="test-model",
            runner=fake_runner,
        )

        self.assertEqual(result, "剪辑节奏包")

    def test_default_editing_output_path_uses_scene_when_present(self):
        path = default_editing_output_path(Path("/project"), "4")

        self.assertEqual(path, Path("/project/outputs/editing/scene-04-editing-pack.md"))

    def test_default_editing_output_path_uses_general_pack_without_scene(self):
        path = default_editing_output_path(Path("/project"), None)

        self.assertEqual(path, Path("/project/outputs/editing/editing-pack.md"))

    def test_build_editing_request_text_combines_prompt_file_and_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            prompt_file = Path(tmp) / "request.md"
            prompt_file.write_text("文件里的剪辑需求", encoding="utf-8")

            result = build_editing_request_text(
                prompt="命令行需求",
                prompt_file=prompt_file,
                scene="04",
                platform="抖音",
                duration="60秒",
            )

        self.assertIn("文件里的剪辑需求", result)
        self.assertIn("第04场", result)
        self.assertIn("抖音", result)
        self.assertIn("60秒", result)
        self.assertNotIn("命令行需求", result)

    def test_build_editing_dry_run_output_does_not_call_api(self):
        output = build_editing_dry_run_output(
            request_text="生成剪辑节奏",
            script_context="剧本",
            storyboard_context="分镜包",
            audio_context="音频包",
            retention_context="留存报告",
            skill_context="规则",
            platform="抖音",
            duration="60秒",
            pace_style="紧凑悲壮",
        )

        self.assertIn("# 剪辑节奏本地预览", output)
        self.assertIn("未调用 OpenAI API", output)
        self.assertIn("生成剪辑节奏", output)
        self.assertIn("分镜包", output)
        self.assertIn("音频包", output)
        self.assertIn("留存报告", output)

    def test_editing_skill_list_loads_rhythm_audio_and_retention_rules(self):
        self.assertEqual(
            EDITING_SKILLS,
            ["short-video-editing-rhythm", "yuju-audio-soundscape", "audience-retention-psychology"],
        )


if __name__ == "__main__":
    unittest.main()
