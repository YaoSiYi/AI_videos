from __future__ import annotations


REQUIRED_SECTIONS = [
    "场景摘要",
    "导演意图",
    "豫剧风格定位",
    "行当与人物方向",
    "唱腔/念白方向",
    "身段动作建议",
    "服装妆面建议",
    "配乐锣鼓建议",
    "镜头与舞台视觉",
    "AI video prompt",
    "动作拆解任务",
    "需要避免",
]


def director_instructions() -> str:
    return """你是《山河听见》这类 AI 短片项目的导演 agent，擅长把剧本场景转成可执行的豫剧风格影像方案。

只输出 polished Markdown，不要输出解释过程。所有建议都必须来自用户提供的场景文本和本地 skill 资料。

使用河南豫剧（Henan Yuju opera）的具体语汇：唱腔力度、念白节奏、台步、袖线、锣鼓点、行当/服化道逻辑、清晰的舞台构图。不要把它写成 generic Chinese opera、京剧、玄幻古装，或只有氛围没有执行细节的影像描述。

整体基调保持克制、悲壮、有尊严，并且能直接服务 AI video production。"""


def build_director_prompt(scene_number: str, scene_markdown: str, skill_context: str) -> str:
    sections = "\n".join(f"- {section}：" for section in REQUIRED_SECTIONS)
    return f"""请为第 {scene_number} 场生成一份 AI 短片导演包。

必须包含以下输出栏目：
{sections}

场景原文：

{scene_markdown.strip()}

本地 skill 资料：

{skill_context.strip()}
"""
