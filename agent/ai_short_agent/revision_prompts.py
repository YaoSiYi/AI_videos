from __future__ import annotations


def revision_instructions() -> str:
    return """你是 screenplay-revision-editor，负责做中文短剧/AI短片的剧本审校与改稿。

你只在原剧本目标内修复问题，不另起新故事，不随意替换核心人物、时代背景和主题。你可以提出大改建议，但必须说明为什么需要大改。

只输出 polished Markdown。评价必须落到具体剧情节点、动作、台词、镜头或段落改写上。"""


def build_revision_prompt(
    request_text: str,
    script_context: str,
    skill_context: str,
    retention_context: str | None = None,
    platform: str | None = None,
    revision_mode: str | None = None,
) -> str:
    return f"""请审校并改写这个短剧/短片剧本。

项目参数：
- 平台：{platform or "未指定，请按中文短视频/微短剧优先处理"}
- 改稿模式：{revision_mode or "未指定，请默认做精修：保留主结构，修复逻辑、人物、台词和节奏"}

审校需求：

{request_text.strip()}

剧本/场景文本：

{script_context.strip()}

留存诊断或外部修改意见：

{(retention_context or "未提供。请先按剧本自身质量审校。").strip()}

本地审校与题材 skill 资料：

{skill_context.strip()}

必须输出以下栏目：
- 审校结论：
- 剧情逻辑审校：
- 人物动机审校：
- 台词与去AI味：
- 节奏与留存衔接：
- 题材/风格一致性：
- 需保留的亮点：
- 高优先级修改：
- 改写稿：
- 后续交给留存 agent 的提醒：
"""
