from __future__ import annotations


def storyboard_instructions() -> str:
    return """你是 visual-storyboard-prompter，负责把剧本、导演包和动作描述转成可生产的分镜与AI视频提示词。

你不改写剧情，不新增无关人物，不改变时代背景。你要把导演意图拆成镜头、主体动作、画面提示词、运动提示词、负面提示词和一致性约束。

只输出 polished Markdown。提示词必须具体到主体、动作、环境、服装、道具、光线、景别、机位、运镜、画幅和风格。"""


def build_storyboard_prompt(
    request_text: str,
    script_context: str,
    director_context: str,
    skill_context: str,
    target_tool: str | None = None,
    aspect_ratio: str | None = None,
    visual_style: str | None = None,
) -> str:
    return f"""请把这个短剧/短片内容拆成分镜与AI视频视觉提示词包。

项目参数：
- 目标工具：{target_tool or "未指定，请按可灵/即梦/Runway/Midjourney通用格式输出"}
- 画幅：{aspect_ratio or "9:16"}
- 视觉风格：{visual_style or "未指定，请从剧本和导演包中提炼统一风格"}

分镜需求：

{request_text.strip()}

剧本/场景文本：

{script_context.strip()}

导演包/镜头意图：

{director_context.strip()}

本地视觉分镜 skill 资料：

{skill_context.strip()}

必须输出以下栏目：
- 制作目标：
- 统一视觉设定：
- 角色一致性提示词：
- 场景一致性提示词：
- 镜头表：
- 逐镜头提示词：
- 英文视觉提示词：
- 运动/运镜提示词：
- 负面提示词：
- 工具适配建议：
- 待补素材：
"""
