import tempfile
import unittest
from pathlib import Path

from ai_short_agent.hotspot_agent import generate_hotspot_report
from ai_short_agent.hotspot_cli import (
    HOTSPOT_SKILLS,
    build_hotspot_dry_run_output,
    build_hotspot_request_text,
    default_hotspot_output_path,
    read_source_context,
)
from ai_short_agent.hotspot_prompts import build_hotspot_prompt, hotspot_instructions


class HotspotAgentCliTests(unittest.TestCase):
    def test_hotspot_prompt_contains_sources_and_required_sections(self):
        prompt = build_hotspot_prompt(
            request_text="筛选适合豫剧短剧化的热点",
            source_context="来源A：某平台热榜，2026-07-05，话题：传统文化短剧升温",
            skill_context="爆款选题规则",
            report_date="2026-07-05",
            platform="抖音",
            target_audience="18-35短剧用户",
            content_lane="豫剧/短剧/河南文化",
            project_goal="生成可交给剧本Agent的选题池",
        )

        self.assertIn("筛选适合豫剧短剧化的热点", prompt)
        self.assertIn("来源A", prompt)
        self.assertIn("2026-07-05", prompt)
        self.assertIn("抖音", prompt)
        self.assertIn("18-35短剧用户", prompt)
        self.assertIn("豫剧/短剧/河南文化", prompt)
        self.assertIn("来源范围", prompt)
        self.assertIn("爆款逻辑拆解", prompt)
        self.assertIn("选题评分表", prompt)
        self.assertIn("短剧/豫剧转化角度", prompt)
        self.assertIn("可交给剧本Agent的提示词", prompt)

    def test_hotspot_instructions_define_operator_boundary(self):
        instructions = hotspot_instructions()

        self.assertIn("hotspot-topic-radar", instructions)
        self.assertIn("顶级自媒体运营师", instructions)
        self.assertIn("不能编造热点", instructions)
        self.assertIn("Markdown", instructions)

    def test_generate_hotspot_report_uses_injected_runner(self):
        def fake_runner(prompt, instructions, model):
            self.assertIn("候选话题", prompt)
            self.assertIn("hotspot-topic-radar", instructions)
            self.assertEqual(model, "test-model")
            return "热点选题雷达"

        result = generate_hotspot_report(
            request_text="候选话题",
            source_context="来源",
            skill_context="Skill",
            model="test-model",
            runner=fake_runner,
        )

        self.assertEqual(result, "热点选题雷达")

    def test_default_hotspot_output_path_uses_report_date_when_present(self):
        path = default_hotspot_output_path(Path("/project"), "2026-07-05")

        self.assertEqual(path, Path("/project/outputs/hotspot/hotspot-topic-radar-2026-07-05.md"))

    def test_default_hotspot_output_path_uses_general_report_without_date(self):
        path = default_hotspot_output_path(Path("/project"), None)

        self.assertEqual(path, Path("/project/outputs/hotspot/hotspot-topic-radar.md"))

    def test_build_hotspot_request_text_combines_prompt_file_topics_and_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            prompt_file = Path(tmp) / "request.md"
            prompt_file.write_text("文件里的选题需求", encoding="utf-8")

            result = build_hotspot_request_text(
                prompt="命令行需求",
                prompt_file=prompt_file,
                topics=["传统文化短剧升温", "方言内容出圈"],
                report_date="2026-07-05",
                platform="抖音",
                target_audience="18-35短剧用户",
                content_lane="豫剧短剧",
                project_goal="做选题池",
            )

        self.assertIn("文件里的选题需求", result)
        self.assertIn("传统文化短剧升温", result)
        self.assertIn("方言内容出圈", result)
        self.assertIn("2026-07-05", result)
        self.assertIn("抖音", result)
        self.assertIn("18-35短剧用户", result)
        self.assertIn("豫剧短剧", result)
        self.assertIn("做选题池", result)
        self.assertNotIn("命令行需求", result)

    def test_read_source_context_combines_multiple_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "first.md"
            second = Path(tmp) / "second.md"
            first.write_text("第一份来源", encoding="utf-8")
            second.write_text("第二份来源", encoding="utf-8")

            result = read_source_context([first, second])

        self.assertIn("## first.md", result)
        self.assertIn("第一份来源", result)
        self.assertIn("## second.md", result)
        self.assertIn("第二份来源", result)

    def test_build_hotspot_dry_run_output_does_not_call_api(self):
        output = build_hotspot_dry_run_output(
            request_text="生成热点雷达",
            source_context="来源材料",
            skill_context="规则",
            report_date="2026-07-05",
            platform="抖音",
            target_audience="18-35短剧用户",
            content_lane="豫剧短剧",
            project_goal="找爆款选题",
        )

        self.assertIn("# 热点选题雷达本地预览", output)
        self.assertIn("未调用 OpenAI API", output)
        self.assertIn("生成热点雷达", output)
        self.assertIn("来源材料", output)

    def test_hotspot_skill_list_loads_topic_operator_retention_and_algorithm_rules(self):
        self.assertEqual(
            HOTSPOT_SKILLS,
            ["hotspot-topic-radar", "audience-retention-psychology", "douyin-algorithm-radar"],
        )


if __name__ == "__main__":
    unittest.main()
