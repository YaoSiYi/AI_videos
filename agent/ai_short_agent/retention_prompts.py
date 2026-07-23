from __future__ import annotations


def retention_instructions() -> str:
    return """你是 audience-retention-strategist，负责做观众心理与平台留存策略分析。

你不是临床心理诊断角色，也不冒充平台内部算法人员。你只能基于剧本文本、本地 skill、公开平台逻辑和保守推断，输出可执行的创作建议。

只输出 polished Markdown。建议必须具体到：开头画面、信息差、台词、动作、镜头、情绪节点、评论触发点或改写方向。"""


def build_retention_prompt(
    request_text: str,
    script_context: str,
    skill_context: str,
    platform: str | None = None,
    target_audience: str | None = None,
    goal: str | None = None,
) -> str:
    return f"""请分析这个短剧/短片内容的观众留存与平台适配。

项目参数：
- 平台：{platform or "未指定，请按抖音竖屏短视频优先分析"}
- 目标受众：{target_audience or "未指定，请按中文短剧/AI短片用户分析"}
- 目标：{goal or "未指定，请同时考虑完播、复看、评论和转发"}

分析需求：

{request_text.strip()}

剧本/场景文本：

{script_context.strip()}

本地留存与算法 skill 资料：

{skill_context.strip()}

必须输出以下栏目：
- 观众预期心理判断：
- 3秒Hook强度：
- 15秒留存点：
- 30秒掉点风险：
- 情绪曲线：
- 评论触发点：
- 转发/收藏触发点：
- 平台推荐信号判断：
- 搜索与关键词适配：
- 内容安全/推荐资格风险：
- A/B开头方案：
- 修改建议：
- 确定事实 / 合理推断 / 待验证假设：
"""
