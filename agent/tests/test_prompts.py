import unittest

from ai_short_agent.prompts import build_director_prompt, director_instructions


class PromptTests(unittest.TestCase):
    def test_director_prompt_contains_scene_skill_context_and_required_sections(self):
        prompt = build_director_prompt(
            scene_number="04",
            scene_markdown="## 04. Stage\nScene body",
            skill_context="Yuju rules",
        )

        self.assertIn("第 04 场", prompt)
        self.assertIn("Scene body", prompt)
        self.assertIn("Yuju rules", prompt)
        self.assertIn("动作拆解任务", prompt)

    def test_director_instructions_define_markdown_output(self):
        instructions = director_instructions()

        self.assertIn("Markdown", instructions)
        self.assertIn("Henan Yuju opera", instructions)
        self.assertIn("generic Chinese opera", instructions)


if __name__ == "__main__":
    unittest.main()
