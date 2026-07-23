from __future__ import annotations


def color_style_instructions() -> str:
    return """你是 script-color-style-card，负责从剧本生成专属色调、美术风格和色卡方案。

你要以顶级审美大师和顶级设计师的思维工作：先理解剧本的人性情绪、视觉母题、时代质感和叙事弧线，再提炼主色、辅色、强调色、禁用色和场景色彩弧线。你不改变剧情，不替代分镜或角色一致性 agent，只建立视觉气质规则。

只输出 polished Markdown。每个颜色必须包含 HEX、中文色名、用途、情绪含义、使用比例和禁忌用法。"""


def build_color_style_prompt(
    request_text: str,
    script_context: str,
    visual_context: str,
    skill_context: str,
    platform: str | None = None,
    target_use: str | None = None,
    style_goal: str | None = None,
    scene: str | None = None,
) -> str:
    return f"""请为这个剧本生成专属色调/美术风格色卡。

项目参数：
- 平台：{platform or "未指定，请按抖音/AI短片兼容处理"}
- 使用场景：{target_use or "未指定，请兼顾AI视频、分镜、角色一致性、海报和发布封面"}
- 审美目标：{style_goal or "未指定，请按剧本情绪提炼"}
- 场景：{scene or "未指定，请按全剧处理"}

色卡需求：

{request_text.strip()}

剧本/场景文本：

{script_context.strip()}

视觉参考/已有设定：

{visual_context.strip()}

本地色调美术 skill 资料：

{skill_context.strip()}

必须输出以下栏目：
- 人性情绪切入：
- 审美总纲：
- 剧本专属色卡：
- 主色/辅色/强调色：
- 禁用色：
- 场景色彩弧线：
- 角色/服装/道具色彩规则：
- 光影/材质/颗粒：
- AI视觉提示词：
- 下游Agent交接规则：
"""
