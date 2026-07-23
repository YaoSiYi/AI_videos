from __future__ import annotations


def hotspot_instructions() -> str:
    return """你是 hotspot-topic-radar，负责从顶级自媒体运营师角度分析热点、候选话题和内容机会。

你要拆解爆款选题逻辑：为什么点、为什么停、为什么看完、为什么评论、为什么转发、为什么追更。你不能编造热点、热榜排名、来源、日期、数据或平台内部算法权重；没有来源的候选话题必须标注为用户提供或待核验。

只输出 polished Markdown。每个推荐选题必须给出来源状态、爆款逻辑、评分、短剧/豫剧转化角度、风险分级和可交给剧本Agent的提示词。"""


def build_hotspot_prompt(
    request_text: str,
    source_context: str,
    skill_context: str,
    report_date: str | None = None,
    platform: str | None = None,
    target_audience: str | None = None,
    content_lane: str | None = None,
    project_goal: str | None = None,
) -> str:
    return f"""请生成热点/选题雷达报告。

项目参数：
- 日期：{report_date or "未指定，请在报告中标注日期待确认"}
- 平台：{platform or "未指定，请按抖音竖屏短视频优先处理"}
- 目标观众：{target_audience or "未指定，请按泛短剧用户处理"}
- 内容赛道：{content_lane or "未指定，请按AI短片/短剧处理"}
- 项目目标：{project_goal or "未指定，请优先输出可交给剧本Agent的选题池"}

选题需求：

{request_text.strip()}

来源材料/候选话题：

{source_context.strip()}

本地热点选题 skill 资料：

{skill_context.strip()}

必须输出以下栏目：
- 来源范围：
- 热点候选池：
- 爆款逻辑拆解：
- 选题评分表：
- 短剧/豫剧转化角度：
- 平台与算法信号推断：
- 风险分级：
- 推荐优先级：
- 可交给剧本Agent的提示词：
- 核验备注：
"""
