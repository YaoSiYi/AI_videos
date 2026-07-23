---
name: visual-consistency-keeper
description: Use when Codex needs to maintain or audit visual consistency for AI short films, including character sheets, scene bibles, costume continuity, prop continuity, face consistency, era consistency, shot-by-shot drift checks, image/video prompt repair, or consistency constraints for tools like Kling, Jimeng, Runway, Midjourney, 可灵, 即梦, 角色一致性, 场景一致性, 服装一致性, 道具一致性, 变脸检查, or visual bible.
---

# Visual Consistency Keeper

## 用途

为 AI 短片建立角色/场景视觉一致性控制。它不改写剧情，专门把剧本、角色设定、场景设定和分镜提示词整理成可复用的视觉档案，并检查逐镜头是否存在变脸、服装跳变、时代错乱、道具缺失和场景漂移。

## 使用流程

1. 读取剧本或分场文本，确定出现的人物、地点、时代和关键道具。
2. 读取 `references/character-consistency.md`，建立角色视觉档案。
3. 读取 `references/scene-consistency.md`，建立场景视觉档案。
4. 对照分镜/视觉提示词包，逐镜头标注一致性风险和返修提示词。
5. 如果涉及豫剧/河南/戏曲元素，结合 `yuju-opera-style` 保持服装、身段、锣鼓和舞台元素稳定。

## 标准输出

```text
一致性目标：
角色视觉档案：
场景视觉档案：
服装/道具锁定：
逐镜头一致性检查：
漂移风险清单：
统一正向提示词：
统一负面提示词：
返修提示词：
待补参考图：
```

## 质量规则

- 明确哪些元素必须跨镜头固定：脸型、年龄、发型、服装、主道具、时代质感、舞台空间。
- 对每个风险给出可复制的返修提示词，不只写“保持一致”。
- 不把角色做成现代影楼感、游戏皮肤感或廉价 cosplay 感，除非用户明确要求。
- 戏曲元素要具体到水袖、盔头、枪穗、台步、锣鼓、布景和舞台旧化程度。
- 负面提示词必须覆盖变脸、服装突变、现代物品、水印、字幕、畸形手、重复人物和背景污染。
