---
name: script-color-style-card
description: Use when Codex needs to create a script-specific color palette, art direction, color bible, visual tone guide, cinematic palette, AI video color prompt, cover color system, scene color arc, or aesthetic rules for a short film or micro-drama. Trigger for 色卡, 色调, 美术风格, 整体色调, 专属色卡, 视觉气质, 调色, 电影感, 配色, or art direction.
---

# Script Color Style Card

## 用途

从顶级审美大师和顶级设计师角度，把剧本、场景、人物、道具、情绪和平台用途转成专属色卡与美术风格方案。它不改变剧情，也不替代分镜、一致性或发布包装 agent；它提供统一视觉气质和色彩规则。

## 使用流程

1. 先读剧本，提炼人性情绪切入、视觉母题、时代质感和叙事弧线。
2. 读取 `references/palette-design.md`，生成主色、辅色、强调色、禁用色和色彩比例。
3. 读取 `references/scene-color-arc.md`，把每个场景映射到色彩变化。
4. 读取 `references/ai-visual-handoff.md`，输出给分镜、角色一致性、AI 视频、海报和发布封面的交接提示词。
5. 如果剧本含豫剧/河南/传统文化，结合 `yuju-opera-style` 保持文化质感，避免泛戏曲滤镜。

## 标准输出

```text
人性情绪切入：
审美总纲：
剧本专属色卡：
主色/辅色/强调色：
禁用色：
场景色彩弧线：
角色/服装/道具色彩规则：
光影/材质/颗粒：
AI视觉提示词：
下游Agent交接规则：
```

## 质量规则

- 色彩必须来自剧本情绪、人物关系、时代质感和视觉母题，不做任意好看的配色。
- 每个颜色要给 HEX、中文名、用途、情绪含义和使用比例。
- 强调色要克制，尤其是红色、金色、蓝色等高情绪颜色，不要滥用。
- 禁用色要明确说明为什么破坏题材尊严或视觉统一。
- 输出要能直接交给分镜视觉、角色/场景一致性、发布包装和 AI 视频提示词使用。
