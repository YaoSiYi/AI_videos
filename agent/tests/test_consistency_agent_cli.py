import tempfile
import unittest
from pathlib import Path

from ai_short_agent.consistency_agent import generate_consistency_pack
from ai_short_agent.consistency_cli import (
    CONSISTENCY_SKILLS,
    build_consistency_dry_run_output,
    build_consistency_request_text,
    default_consistency_output_path,
)
from ai_short_agent.consistency_prompts import (
    build_consistency_prompt,
    consistency_instructions,
)


class ConsistencyAgentCliTests(unittest.TestCase):
    def test_consistency_prompt_contains_references_and_required_sections(self):
        prompt = build_consistency_prompt(
            request_text="检查第04场角色和场景一致性",
            script_context="玉铃水袖一展，红枪穗闪过",
            storyboard_context="S04-001 低角度推进",
            character_context="玉铃：青衣，水袖，红枪穗",
            scene_context="破戏台，欢迎布条，白日",
            skill_context="一致性规则",
            target_tool="可灵",
            aspect_ratio="9:16",
        )

        self.assertIn("检查第04场角色和场景一致性", prompt)
        self.assertIn("玉铃水袖", prompt)
        self.assertIn("S04-001", prompt)
        self.assertIn("青衣", prompt)
        self.assertIn("破戏台", prompt)
        self.assertIn("一致性规则", prompt)
        self.assertIn("可灵", prompt)
        self.assertIn("角色视觉档案", prompt)
        self.assertIn("逐镜头一致性检查", prompt)
        self.assertIn("返修提示词", prompt)

    def test_consistency_instructions_define_boundary(self):
        instructions = consistency_instructions()

        self.assertIn("visual-consistency-keeper", instructions)
        self.assertIn("角色一致性", instructions)
        self.assertIn("不改写剧情", instructions)
        self.assertIn("Markdown", instructions)

    def test_generate_consistency_pack_uses_injected_runner(self):
        def fake_runner(prompt, instructions, model):
            self.assertIn("第04场", prompt)
            self.assertIn("visual-consistency-keeper", instructions)
            self.assertEqual(model, "test-model")
            return "一致性控制包"

        result = generate_consistency_pack(
            request_text="第04场",
            script_context="剧本文本",
            storyboard_context="分镜包",
            character_context="角色设定",
            scene_context="场景设定",
            skill_context="Skill",
            model="test-model",
            runner=fake_runner,
        )

        self.assertEqual(result, "一致性控制包")

    def test_default_consistency_output_path_uses_scene_when_present(self):
        path = default_consistency_output_path(Path("/project"), "4")

        self.assertEqual(path, Path("/project/outputs/consistency/scene-04-consistency-pack.md"))

    def test_default_consistency_output_path_uses_general_pack_without_scene(self):
        path = default_consistency_output_path(Path("/project"), None)

        self.assertEqual(path, Path("/project/outputs/consistency/consistency-pack.md"))

    def test_build_consistency_request_text_combines_prompt_file_and_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            prompt_file = Path(tmp) / "request.md"
            prompt_file.write_text("文件里的一致性需求", encoding="utf-8")

            result = build_consistency_request_text(
                prompt="命令行需求",
                prompt_file=prompt_file,
                scene="04",
                target_tool="即梦",
                aspect_ratio="9:16",
            )

        self.assertIn("文件里的一致性需求", result)
        self.assertIn("第04场", result)
        self.assertIn("即梦", result)
        self.assertIn("9:16", result)
        self.assertNotIn("命令行需求", result)

    def test_build_consistency_dry_run_output_does_not_call_api(self):
        output = build_consistency_dry_run_output(
            request_text="检查一致性",
            script_context="剧本",
            storyboard_context="分镜包",
            character_context="角色设定",
            scene_context="场景设定",
            skill_context="规则",
            target_tool="可灵",
            aspect_ratio="9:16",
        )

        self.assertIn("# 角色场景一致性本地预览", output)
        self.assertIn("未调用 OpenAI API", output)
        self.assertIn("检查一致性", output)
        self.assertIn("分镜包", output)
        self.assertIn("角色设定", output)
        self.assertIn("场景设定", output)

    def test_consistency_skill_list_loads_visual_and_yuju_rules(self):
        self.assertEqual(
            CONSISTENCY_SKILLS,
            ["visual-consistency-keeper", "visual-storyboard-prompter", "yuju-opera-style"],
        )


if __name__ == "__main__":
    unittest.main()
