import tempfile
import unittest
from pathlib import Path

from ai_short_agent.publishing_agent import generate_publishing_pack
from ai_short_agent.publishing_cli import (
    PUBLISHING_SKILLS,
    build_publishing_dry_run_output,
    build_publishing_request_text,
    default_publishing_output_path,
)
from ai_short_agent.publishing_prompts import (
    build_publishing_prompt,
    publishing_instructions,
)


class PublishingAgentCliTests(unittest.TestCase):
    def test_publishing_prompt_contains_context_and_required_sections(self):
        prompt = build_publishing_prompt(
            request_text="为第04场做抖音发布包装",
            script_context="玉铃唱河南腔，不唱投降",
            editing_context="0-3秒低角度推进，字幕先给誓言",
            retention_context="3秒Hook强，15秒需要反转，评论点是民族气节",
            skill_context="发布包装规则",
            platform="抖音",
            target_audience="18-35短剧用户",
            publish_goal="提高点击、评论和转发",
            package_style="悲壮热血",
        )

        self.assertIn("为第04场做抖音发布包装", prompt)
        self.assertIn("玉铃唱河南腔", prompt)
        self.assertIn("0-3秒", prompt)
        self.assertIn("15秒需要反转", prompt)
        self.assertIn("抖音", prompt)
        self.assertIn("18-35短剧用户", prompt)
        self.assertIn("悲壮热血", prompt)
        self.assertIn("观众点击心理判断", prompt)
        self.assertIn("标题方案", prompt)
        self.assertIn("封面文案", prompt)
        self.assertIn("置顶评论", prompt)
        self.assertIn("A/B发布版本", prompt)

    def test_publishing_instructions_define_psychology_boundary(self):
        instructions = publishing_instructions()

        self.assertIn("publishing-psychology-packager", instructions)
        self.assertIn("发布包装", instructions)
        self.assertIn("不是临床心理诊断", instructions)
        self.assertIn("Markdown", instructions)

    def test_generate_publishing_pack_uses_injected_runner(self):
        def fake_runner(prompt, instructions, model):
            self.assertIn("第04场", prompt)
            self.assertIn("publishing-psychology-packager", instructions)
            self.assertEqual(model, "test-model")
            return "发布包装包"

        result = generate_publishing_pack(
            request_text="第04场",
            script_context="剧本文本",
            editing_context="剪辑包",
            retention_context="留存报告",
            skill_context="Skill",
            model="test-model",
            runner=fake_runner,
        )

        self.assertEqual(result, "发布包装包")

    def test_default_publishing_output_path_uses_scene_when_present(self):
        path = default_publishing_output_path(Path("/project"), "4")

        self.assertEqual(path, Path("/project/outputs/publishing/scene-04-publishing-pack.md"))

    def test_default_publishing_output_path_uses_general_pack_without_scene(self):
        path = default_publishing_output_path(Path("/project"), None)

        self.assertEqual(path, Path("/project/outputs/publishing/publishing-pack.md"))

    def test_build_publishing_request_text_combines_prompt_file_and_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            prompt_file = Path(tmp) / "request.md"
            prompt_file.write_text("文件里的发布包装需求", encoding="utf-8")

            result = build_publishing_request_text(
                prompt="命令行需求",
                prompt_file=prompt_file,
                scene="04",
                platform="抖音",
                target_audience="18-35短剧用户",
                publish_goal="提高点击率",
            )

        self.assertIn("文件里的发布包装需求", result)
        self.assertIn("第04场", result)
        self.assertIn("抖音", result)
        self.assertIn("18-35短剧用户", result)
        self.assertIn("提高点击率", result)
        self.assertNotIn("命令行需求", result)

    def test_build_publishing_dry_run_output_does_not_call_api(self):
        output = build_publishing_dry_run_output(
            request_text="生成发布包装",
            script_context="剧本",
            editing_context="剪辑包",
            retention_context="留存报告",
            skill_context="规则",
            platform="抖音",
            target_audience="18-35短剧用户",
            publish_goal="提高点击、评论和转发",
            package_style="悲壮热血",
        )

        self.assertIn("# 发布包装本地预览", output)
        self.assertIn("未调用 OpenAI API", output)
        self.assertIn("生成发布包装", output)
        self.assertIn("剪辑包", output)
        self.assertIn("留存报告", output)

    def test_publishing_skill_list_loads_packaging_psychology_and_algorithm_rules(self):
        self.assertEqual(
            PUBLISHING_SKILLS,
            [
                "publishing-psychology-packager",
                "audience-retention-psychology",
                "douyin-algorithm-radar",
            ],
        )


if __name__ == "__main__":
    unittest.main()
