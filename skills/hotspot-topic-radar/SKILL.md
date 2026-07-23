---
name: hotspot-topic-radar
description: Use when Codex needs to analyze hot topics, trend candidates, content opportunities, viral topic logic, self-media topic selection, short-video topic pools, Douyin-style trend fit, or handoff prompts for short drama creation. Trigger for 热点雷达, 选题雷达, 今日热点, 爆款选题, 自媒体运营, 选题池, 热榜分析, 蹭热点, or 内容机会.
---

# Hotspot Topic Radar

## 用途

从顶级自媒体运营师角度，把公开热点、用户给出的候选话题或来源材料整理成可执行选题池。它不负责编造热榜，也不替代实时抓取工具；它负责核验意识、爆款逻辑判断、短剧转化和风险分级。

## 使用流程

1. 明确日期、平台、目标观众、内容赛道和项目目标。
2. 读取用户提供的来源材料或候选话题；没有来源时必须标注“待核验”。
3. 读取 `references/viral-topic-logic.md`，拆解爆款选题的传播动因。
4. 读取 `references/topic-scoring.md`，给出选题评分、优先级和安全边界。
5. 读取 `references/short-drama-conversion.md`，把高分热点转成短剧/豫剧/河南文化可拍角度。

## 标准输出

```text
来源范围：
热点候选池：
爆款逻辑拆解：
选题评分表：
短剧/豫剧转化角度：
平台与算法信号推断：
风险分级：
推荐优先级：
可交给剧本Agent的提示词：
核验备注：
```

## 质量规则

- 不能编造热点、排名、来源、日期、数据或平台内部规则。
- 没有来源的候选话题可以分析，但必须标注“用户提供/待核验”。
- 红色风险话题不推荐娱乐化、段子化或短剧煽动化处理。
- 爆款逻辑要具体到“为什么点、为什么看完、为什么评论、为什么转发、为什么追更”。
- 选题建议要能交给剧本生成、留存策略、发布包装或总控编排 agent 继续使用。
