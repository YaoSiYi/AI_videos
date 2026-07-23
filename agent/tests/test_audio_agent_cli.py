import tempfile
import unittest
from pathlib import Path

from ai_short_agent.audio_agent import generate_audio_pack
from ai_short_agent.audio_cli import (
    AUDIO_SKILLS,
    build_audio_dry_run_output,
    build_audio_request_text,
    default_audio_output_path,
)
from ai_short_agent.audio_prompts import (
    audio_instructions,
    build_audio_prompt,
)


class AudioAgentCliTests(unittest.TestCase):
    def test_audio_prompt_contains_context_and_required_sections(self):
        prompt = build_audio_prompt(
            request_text="为第04场做豫剧唱腔和音效设计",
            script_context="玉铃唱河南腔，不唱投降",
            storyboard_context="S04-001 低角度推进",
            consistency_context="玉铃固定水袖和红枪穗",
            audio_reference_context="锣鼓由喜转烈",
            skill_context="音频规则",
            platform="抖音",
            duration="60秒",
            audio_style="豫剧悲壮电影感",
        )

        self.assertIn("为第04场做豫剧唱腔和音效设计", prompt)
        self.assertIn("玉铃唱河南腔", prompt)
        self.assertIn("S04-001", prompt)
        self.assertIn("红枪穗", prompt)
        self.assertIn("锣鼓由喜转烈", prompt)
        self.assertIn("抖音", prompt)
        self.assertIn("60秒", prompt)
        self.assertIn("唱腔/板式设计", prompt)
        self.assertIn("逐镜头音效表", prompt)
        self.assertIn("AI音乐提示词", prompt)

    def test_audio_instructions_define_sound_design_boundary(self):
        instructions = audio_instructions()

        self.assertIn("yuju-audio-soundscape", instructions)
        self.assertIn("音乐", instructions)
        self.assertIn("不改写剧情", instructions)
        self.assertIn("Markdown", instructions)

    def test_generate_audio_pack_uses_injected_runner(self):
        def fake_runner(prompt, instructions, model):
            self.assertIn("第04场", prompt)
            self.assertIn("yuju-audio-soundscape", instructions)
            self.assertEqual(model, "test-model")
            return "音乐音效唱腔包"

        result = generate_audio_pack(
            request_text="第04场",
            script_context="剧本文本",
            storyboard_context="分镜包",
            consistency_context="一致性包",
            audio_reference_context="音效参考",
            skill_context="Skill",
            model="test-model",
            runner=fake_runner,
        )

        self.assertEqual(result, "音乐音效唱腔包")

    def test_default_audio_output_path_uses_scene_when_present(self):
        path = default_audio_output_path(Path("/project"), "4")

        self.assertEqual(path, Path("/project/outputs/audio/scene-04-audio-pack.md"))

    def test_default_audio_output_path_uses_general_pack_without_scene(self):
        path = default_audio_output_path(Path("/project"), None)

        self.assertEqual(path, Path("/project/outputs/audio/audio-pack.md"))

    def test_build_audio_request_text_combines_prompt_file_and_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            prompt_file = Path(tmp) / "request.md"
            prompt_file.write_text("文件里的音频需求", encoding="utf-8")

            result = build_audio_request_text(
                prompt="命令行需求",
                prompt_file=prompt_file,
                scene="04",
                platform="抖音",
                duration="60秒",
            )

        self.assertIn("文件里的音频需求", result)
        self.assertIn("第04场", result)
        self.assertIn("抖音", result)
        self.assertIn("60秒", result)
        self.assertNotIn("命令行需求", result)

    def test_build_audio_dry_run_output_does_not_call_api(self):
        output = build_audio_dry_run_output(
            request_text="生成音频包",
            script_context="剧本",
            storyboard_context="分镜包",
            consistency_context="一致性包",
            audio_reference_context="音效参考",
            skill_context="规则",
            platform="抖音",
            duration="60秒",
            audio_style="豫剧电影感",
        )

        self.assertIn("# 音乐音效唱腔本地预览", output)
        self.assertIn("未调用 OpenAI API", output)
        self.assertIn("生成音频包", output)
        self.assertIn("分镜包", output)
        self.assertIn("音效参考", output)

    def test_audio_skill_list_loads_yuju_and_storyboard_rules(self):
        self.assertEqual(
            AUDIO_SKILLS,
            ["yuju-audio-soundscape", "yuju-opera-style", "visual-storyboard-prompter"],
        )


if __name__ == "__main__":
    unittest.main()
