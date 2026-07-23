---
name: audience-retention-psychology
description: Use when Codex needs to analyze audience retention, viewer psychology, curiosity gaps, expectation management, emotional hooks, short-video watch-through risk, comment triggers, repost triggers, or script drop-off points. Trigger for 观众心理, 留存, 完播, 3秒Hook, 掉点, 预期心理值, 好奇缺口, 情绪曲线, 爆款心理, 评论触发, 转发触发, 短剧追看, or retention strategy.
---

# Audience Retention Psychology

## 用途

用稳定的人性心理模型分析短视频/短剧剧本的留存、追看和互动潜力。它不是临床心理诊断，也不模拟“顶级心理分析师”的身份；它把行为心理学、叙事心理和短视频创作经验转成可执行的剧本诊断框架。

## 使用流程

1. 先判断用户任务：选题评估、开头诊断、整集留存诊断、A/B Hook、评论/转发触发，或剧本返修。
2. 读取 `references/psychology-models.md`，用稳定心理模型分析观众为什么停留、划走、评论或追更。
3. 读取 `references/retention-diagnostics.md`，按 3 秒、15 秒、30 秒、结尾四个节点诊断。
4. 输出必须具体到剧本动作、台词、镜头、信息差或情绪点，不要只说“加强冲突”。

## 标准输出

```text
观众预期心理判断：
3秒Hook强度：
15秒留存点：
30秒掉点风险：
情绪曲线：
评论触发点：
转发/收藏触发点：
A/B开头方案：
修改建议：
```

## 质量规则

- 每条建议必须对应一个观众心理机制，例如好奇缺口、损失厌恶、身份代入、道德愤怒、未完成效应。
- 不要把“刺激”误认为“留存”。留存来自持续未闭合的问题和逐步升级的情绪回报。
- 不要用低俗、猎奇、歧视或伤害群体尊严的方式制造停留。
- 如果无法判断平台算法，只判断观众心理，并提示需要结合 `douyin-algorithm-radar`。
