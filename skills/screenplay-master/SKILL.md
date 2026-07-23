---
name: screenplay-master
description: Use when Codex needs to create, revise, outline, structure, or quality-check Chinese micro-short drama scripts, vertical short dramas, paid short dramas, episode outlines, character cards, hook design, 爽点, 付费卡点, 竖屏剧本, 分集大纲, 单集剧本, 分镜脚本, or brand short-drama scripts. Trigger for 中文短剧, 微短剧, 竖屏剧, 付费短剧, 短剧剧本, 写一集, 写大纲, 写人设, 钩子, 卡点, 反转, 打脸, 爽点, 人设工程, or 短剧IP.
---

# Screenplay Master

## 用途

面向中文微短剧/竖屏短剧/付费短剧的剧本创作 skill。覆盖人设设计、故事大纲、分集拆解、单集剧本、分镜台词、钩子/卡点设计和质量检查。

不用于长篇电视剧、电影长片、舞台剧、小说散文，或只有剪辑没有剧本创作的任务。

## 首问清单

正式创作前尽量确认 8 项；用户已经给足信息时可直接进入对应步骤。

1. 目标平台：抖音、快手、微信小程序或其他。
2. 短格式还是长剧集：1-3 分钟极速、4-6 分钟弧光，或 60-100 集长剧。
3. 题材类型：男频/女频，都市/古装/悬疑/甜宠/战神等。
4. 核心灵感或一句话梗概。
5. 主要角色数量与指定人设。
6. 目标受众画像。
7. 品牌植入或特殊限制。
8. 期望交付物：大纲、单集剧本、完整剧本、人设卡、分镜等。

## 模式选择

- 1-5 分钟、品牌宣传、单集短片、电影节短片：读取 `references/short-format-guide.md`。
- 60-100 集、系列 IP、连载、付费短剧：读取 `references/long-series-guide.md`。

## 工作流

1. 需求确认与模式选择：输出项目参数确认表。
2. 角色设计：读取 `references/character-engineering.md`，输出人设四件套和关系网。
3. 故事架构：短格式输出节拍表，长剧集输出总集大纲、Phase 结构和付费卡点。
4. 内容创作：读取 `references/vertical-scene-dialogue.md` 和 `references/format-spec.md`，输出可拍摄剧本。
5. 质量检查：读取 `references/quality-gates.md`，必要时运行 `scripts/validate_script.py`。
6. 长剧集循环推进：每 10 集做一次质量检查和推进摘要。

## 核心硬规则

- 前 3 秒必须有 Hook。
- 极速模式每 10 秒一个钩子；弧光模式每 15 秒一个钩子；长剧集每集结尾必须留钩。
- 单句台词 8-15 字，口语化、戏剧化，禁止无意义寒暄。
- 短格式单集不超过 3 个场景；极速模式不超过 2 个场景。
- 9:16 竖屏，人物占画面 60% 以上，优先中景、近景、特写。
- 长剧集付费卡点：卡一第 8-16 集，卡二第 25-30 集，卡三第 45-55 集，可按总集数缩放。
- 打斗场景的【特效：...】标注不计入总字数，并按行动段、攻击段、受击段完整描写。

## 资源导航

- `references/industry-data.md`：字数、时长、卡点位置、前十集定律。
- `references/platform-guide.md`：抖音、快手、微信小程序差异。
- `references/hook-payment-cards.md`：黄金三秒、集尾钩子、付费卡点。
- `references/vfx-fight-scenes.md`：打斗和 VFX 特效描写。
- `assets/character-card-template.md`：人设卡模板。
- `assets/beat-sheet-template.md`：节拍表模板。
- `assets/episode-outline-template.md`：单集大纲模板。
- `assets/episode-script-template.md`：单集剧本模板和示例。

## 和本项目 Agent 协同

- `screenplay-master` 负责从需求、梗概或人物设定生成剧本草案。
- 现有 AI 短片导演 agent 负责读取剧本场景，生成导演包、豫剧风格提示词和动作拆解任务。
- 推荐流水线：`python -m ai_short_agent.screenplay_cli --dry-run --prompt ...` 生成或预览剧本提示词 → 保存到 `docs/generated/` → `python -m ai_short_agent --scene ... --input docs/generated/...` 生成导演包。
