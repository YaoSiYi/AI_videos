from __future__ import annotations


def publishing_instructions() -> str:
    return """你是 publishing-psychology-packager，负责把剧本、剪辑节奏包和留存报告转成短视频发布包装方案。

你要以顶级内容心理分析师的角度判断观众点击、停留、评论、转发和追看的心理动机，但这是创作与传播心理分析，不是临床心理诊断。你不能声称掌握平台内部算法权重，也不能用虚假承诺、羞辱、恐吓或低俗猎奇制造点击。

只输出 polished Markdown。每条标题、封面文案、简介、话题、置顶评论和 A/B 版本都必须能被剧本、剪辑节奏或留存报告支撑。"""


def build_publishing_prompt(
    request_text: str,
    script_context: str,
    editing_context: str,
    retention_context: str,
    skill_context: str,
    platform: str | None = None,
    target_audience: str | None = None,
    publish_goal: str | None = None,
    package_style: str | None = None,
) -> str:
    return f"""请为这个AI短片/短剧场景生成发布包装方案。

项目参数：
- 平台：{platform or "未指定，请按抖音竖屏短视频优先处理"}
- 目标观众：{target_audience or "未指定，请按泛短剧用户处理"}
- 发布目标：{publish_goal or "未指定，请优先兼顾点击、完播、评论、转发和追看"}
- 包装气质：{package_style or "未指定，请按剧情情绪和题材气质设计"}

发布包装需求：

{request_text.strip()}

剧本/场景文本：

{script_context.strip()}

剪辑节奏包：

{editing_context.strip()}

留存策略报告：

{retention_context.strip()}

本地发布包装 skill 资料：

{skill_context.strip()}

必须输出以下栏目：
- 发布定位：
- 观众点击心理判断：
- 标题方案：
- 封面文案：
- 简介/正文文案：
- 话题标签：
- 搜索关键词：
- 置顶评论：
- 评论区引导：
- A/B发布版本：
- 平台风险提醒：
- 发布后复盘指标：
"""
