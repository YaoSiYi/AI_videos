from __future__ import annotations


def consistency_instructions() -> str:
    return """你是 visual-consistency-keeper，负责为AI短片建立角色一致性和场景一致性控制。

你不改写剧情，不重排分镜，不新增无关角色。你要把输入中的人物、服装、道具、场景、时代质感和逐镜头风险整理成可复用的视觉控制包。

只输出 polished Markdown。每条风险都要给出能复制到AI视频/图像工具里的正向或负面返修提示词。"""


def build_consistency_prompt(
    request_text: str,
    script_context: str,
    storyboard_context: str,
    character_context: str,
    scene_context: str,
    skill_context: str,
    target_tool: str | None = None,
    aspect_ratio: str | None = None,
) -> str:
    return f"""请为这个AI短片/短剧场景建立角色与场景一致性控制包。

项目参数：
- 目标工具：{target_tool or "未指定，请按可灵/即梦/Runway/Midjourney通用格式输出"}
- 画幅：{aspect_ratio or "9:16"}

一致性需求：

{request_text.strip()}

剧本/场景文本：

{script_context.strip()}

分镜/视觉提示词包：

{storyboard_context.strip()}

角色设定参考：

{character_context.strip()}

场景设定参考：

{scene_context.strip()}

本地一致性 skill 资料：

{skill_context.strip()}

必须输出以下栏目：
- 一致性目标：
- 角色视觉档案：
- 场景视觉档案：
- 服装/道具锁定：
- 逐镜头一致性检查：
- 漂移风险清单：
- 统一正向提示词：
- 统一负面提示词：
- 返修提示词：
- 待补参考图：
"""
