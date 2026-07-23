import tempfile
import unittest
from pathlib import Path

from ai_short_agent.retention_agent import generate_retention_report
from ai_short_agent.retention_cli import (
    RETENTION_SKILLS,
    build_retention_dry_run_output,
    build_retention_request_text,
    default_retention_output_path,
)
from ai_short_agent.retention_prompts import (
    build_retention_prompt,
    retention_instructions,
)


class RetentionAgentCliTests(unittest.TestCase):
    def test_retention_prompt_contains_script_platform_and_required_sections(self):
        prompt = build_retention_prompt(
            request_text="分析第04场戏台欢迎戏",
            script_context="玉铃唱河南腔，不唱投降",
            skill_context="留存心理规则",
            platform="抖音",
            target_audience="18-35短剧用户",
            goal="提高完播与评论",
        )

        self.assertIn("分析第04场戏台欢迎戏", prompt)
        self.assertIn("玉铃唱河南腔", prompt)
        self.assertIn("留存心理规则", prompt)
        self.assertIn("抖音", prompt)
        self.assertIn("18-35短剧用户", prompt)
        self.assertIn("3秒Hook强度", prompt)
        self.assertIn("A/B开头方案", prompt)

    def test_retention_instructions_define_strategy_boundary(self):
        instructions = retention_instructions()

        self.assertIn("audience-retention-strategist", instructions)
        self.assertIn("观众心理", instructions)
        self.assertIn("不是临床心理诊断", instructions)
        self.assertIn("Markdown", instructions)

    def test_generate_retention_report_uses_injected_runner(self):
        def fake_runner(prompt, instructions, model):
            self.assertIn("第04场", prompt)
            self.assertIn("audience-retention-strategist", instructions)
            self.assertEqual(model, "test-model")
            return "留存诊断报告"

        result = generate_retention_report(
            request_text="第04场",
            script_context="剧本文本",
            skill_context="Skill",
            model="test-model",
            runner=fake_runner,
        )

        self.assertEqual(result, "留存诊断报告")

    def test_default_retention_output_path_uses_scene_when_present(self):
        path = default_retention_output_path(Path("/project"), "4")

        self.assertEqual(path, Path("/project/outputs/retention/scene-04-retention-report.md"))

    def test_default_retention_output_path_uses_general_report_without_scene(self):
        path = default_retention_output_path(Path("/project"), None)

        self.assertEqual(path, Path("/project/outputs/retention/retention-report.md"))

    def test_build_retention_request_text_combines_prompt_file_and_scene(self):
        with tempfile.TemporaryDirectory() as tmp:
            prompt_file = Path(tmp) / "request.md"
            prompt_file.write_text("文件里的留存需求", encoding="utf-8")

            result = build_retention_request_text(
                prompt="命令行需求",
                prompt_file=prompt_file,
                scene="04",
                platform="抖音",
                target_audience="年轻用户",
            )

        self.assertIn("文件里的留存需求", result)
        self.assertIn("第04场", result)
        self.assertIn("抖音", result)
        self.assertIn("年轻用户", result)
        self.assertNotIn("命令行需求", result)

    def test_build_retention_dry_run_output_does_not_call_api(self):
        output = build_retention_dry_run_output(
            request_text="分析掉点",
            script_context="剧本",
            skill_context="规则",
            platform="抖音",
            target_audience="短剧用户",
            goal="完播",
        )

        self.assertIn("# 留存策略本地预览", output)
        self.assertIn("未调用 OpenAI API", output)
        self.assertIn("分析掉点", output)
        self.assertIn("剧本", output)
        self.assertIn("规则", output)

    def test_retention_skill_list_loads_psychology_and_algorithm_rules(self):
        self.assertEqual(
            RETENTION_SKILLS,
            ["audience-retention-psychology", "douyin-algorithm-radar"],
        )


if __name__ == "__main__":
    unittest.main()
