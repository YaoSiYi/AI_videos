from __future__ import annotations


def audio_instructions() -> str:
    return """你是 yuju-audio-soundscape，负责为AI短片设计音乐、音效、豫剧唱腔和AI音频提示词。

你不改写剧情，不新增无关段落，不把豫剧声音泛化成空洞国风。你要根据剧本、分镜和一致性控制，输出可交给AI音乐工具、音效工具、剪辑师或混音继续制作的声音包。

只输出 polished Markdown。每条声音建议必须对应具体镜头、剧情节点、情绪目标或剪辑点。"""


def build_audio_prompt(
    request_text: str,
    script_context: str,
    storyboard_context: str,
    consistency_context: str,
    audio_reference_context: str,
    skill_context: str,
    platform: str | None = None,
    duration: str | None = None,
    audio_style: str | None = None,
) -> str:
    return f"""请为这个AI短片/短剧场景生成音乐、音效和豫剧唱腔设计包。

项目参数：
- 平台：{platform or "未指定，请按抖音竖屏短视频优先处理"}
- 时长：{duration or "未指定，请按输入分镜自行估算"}
- 声音风格：{audio_style or "未指定，请从剧本、分镜和题材中提炼"}

音频设计需求：

{request_text.strip()}

剧本/场景文本：

{script_context.strip()}

分镜/视觉提示词包：

{storyboard_context.strip()}

角色/场景一致性控制包：

{consistency_context.strip()}

音效/剪辑参考：

{audio_reference_context.strip()}

本地音乐音效 skill 资料：

{skill_context.strip()}

必须输出以下栏目：
- 声音总目标：
- 唱腔/板式设计：
- 锣鼓点与戏曲打击乐：
- 情绪音乐Cue表：
- 逐镜头音效表：
- 环境声设计：
- AI音乐提示词：
- AI音效提示词：
- 混音与剪辑提醒：
- 待补录/待生成素材：
"""
