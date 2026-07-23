import tempfile
import unittest
from pathlib import Path

from ai_short_agent.orchestrator_agent import generate_orchestration_plan
from ai_short_agent.orchestrator_cli import (
    ORCHESTRATOR_SKILLS,
    build_orchestration_dry_run_output,
    build_orchestration_inventory,
    build_orchestration_request_text,
    default_orchestration_output_path,
)
from ai_short_agent.orchestrator_prompts import (
    build_orchestration_prompt,
    orchestration_instructions,
)


class OrchestratorAgentCliTests(unittest.TestCase):
    def test_orchestration_prompt_contains_inventory_and_required_sections(self):
        prompt = build_orchestration_prompt(
            request_text="为第04场安排下一步制作",
            inventory_context="| 留存策略 | 仅有dry-run | outputs/retention/scene-04-retention-report.dry-run.md |",
            skill_context="总控编排规则",
            project_goal="完成第04场发布版",
            platform="抖音",
            target_audience="18-35短剧用户",
            scene="04",
        )

        self.assertIn("为第04场安排下一步制作", prompt)
        self.assertIn("仅有dry-run", prompt)
        self.assertIn("完成第04场发布版", prompt)
        self.assertIn("抖音", prompt)
        self.assertIn("18-35短剧用户", prompt)
        self.assertIn("项目状态总览", prompt)
        self.assertIn("缺失材料", prompt)
        self.assertIn("下一步推荐", prompt)
        self.assertIn("Agent调用顺序", prompt)
        self.assertIn("每步命令草案", prompt)

    def test_orchestration_instructions_define_boundary(self):
        instructions = orchestration_instructions()

        self.assertIn("ai-short-orchestrator", instructions)
        self.assertIn("总控编排", instructions)
        self.assertIn("不直接替代", instructions)
        self.assertIn("Markdown", instructions)

    def test_generate_orchestration_plan_uses_injected_runner(self):
        def fake_runner(prompt, instructions, model):
            self.assertIn("第04场", prompt)
            self.assertIn("ai-short-orchestrator", instructions)
            self.assertEqual(model, "test-model")
            return "总控编排计划"

        result = generate_orchestration_plan(
            request_text="第04场",
            inventory_context="清单",
            skill_context="Skill",
            model="test-model",
            runner=fake_runner,
        )

        self.assertEqual(result, "总控编排计划")

    def test_default_orchestration_output_path_uses_scene_when_present(self):
        path = default_orchestration_output_path(Path("/project"), "4")

        self.assertEqual(path, Path("/project/outputs/orchestration/scene-04-orchestration-plan.md"))

    def test_default_orchestration_output_path_uses_general_plan_without_scene(self):
        path = default_orchestration_output_path(Path("/project"), None)

        self.assertEqual(path, Path("/project/outputs/orchestration/orchestration-plan.md"))

    def test_build_orchestration_request_text_combines_prompt_file_and_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            prompt_file = Path(tmp) / "request.md"
            prompt_file.write_text("文件里的编排需求", encoding="utf-8")

            result = build_orchestration_request_text(
                prompt="命令行需求",
                prompt_file=prompt_file,
                scene="04",
                platform="抖音",
                project_goal="发布第04场",
                target_audience="18-35短剧用户",
            )

        self.assertIn("文件里的编排需求", result)
        self.assertIn("第04场", result)
        self.assertIn("抖音", result)
        self.assertIn("发布第04场", result)
        self.assertIn("18-35短剧用户", result)
        self.assertNotIn("命令行需求", result)

    def test_build_orchestration_inventory_marks_present_dry_run_and_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            script = root / "docs" / "script.md"
            retention_dry = root / "outputs" / "retention" / "scene-04-retention-report.dry-run.md"
            director = root / "outputs" / "scene-04-director-pack.md"
            script.parent.mkdir(parents=True)
            retention_dry.parent.mkdir(parents=True)
            director.parent.mkdir(parents=True, exist_ok=True)
            script.write_text("剧本", encoding="utf-8")
            retention_dry.write_text("留存 dry-run", encoding="utf-8")
            director.write_text("导演包", encoding="utf-8")

            inventory = build_orchestration_inventory(
                project_root=root,
                scene="04",
                input_path=script,
            )

        self.assertIn("| 剧本/场景 | 已具备 |", inventory)
        self.assertIn("| 留存策略 | 仅有dry-run |", inventory)
        self.assertIn("| 导演包 | 已具备 |", inventory)
        self.assertIn("| 剧本审校改稿 | 缺失 |", inventory)
        self.assertIn("优先补齐：剧本审校改稿", inventory)

    def test_build_orchestration_dry_run_output_does_not_call_api(self):
        output = build_orchestration_dry_run_output(
            request_text="安排下一步",
            inventory_context="项目清单",
            skill_context="规则",
            project_goal="完成发布",
            platform="抖音",
            target_audience="18-35短剧用户",
            scene="04",
        )

        self.assertIn("# 总控编排本地预览", output)
        self.assertIn("未调用 OpenAI API", output)
        self.assertIn("安排下一步", output)
        self.assertIn("项目清单", output)

    def test_orchestrator_skill_list_loads_orchestration_rules(self):
        self.assertEqual(ORCHESTRATOR_SKILLS, ["ai-short-orchestrator"])


if __name__ == "__main__":
    unittest.main()
