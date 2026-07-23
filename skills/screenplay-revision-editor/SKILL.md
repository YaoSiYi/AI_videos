---
name: screenplay-revision-editor
description: Use when Codex needs to audit, revise, polish, or rewrite Chinese short-drama scripts, micro-short scripts, scene drafts, dialogue, character motivation, plot logic, pacing, continuity, anti-AI prose, or platform-facing script quality. Trigger for 剧本审校, 改稿, 润色, 人物动机, 剧情逻辑, 台词去AI味, 节奏修复, 短剧精修, 豫剧题材改写, or revision pack.
---

# Screenplay Revision Editor

## 用途

审校并改写短剧/AI 短片剧本。重点不是另起炉灶，而是在原有题材、人物、场景和主题上修复问题，让剧本更连贯、更有画面、更适合后续留存分析和导演包生成。

## 使用流程

1. 先确认输入类型：全剧、单场、分集大纲、留存报告后的返修，或台词专项润色。
2. 读取 `references/revision-checklist.md`，按逻辑、人物、节奏、台词、画面和题材一致性审校。
3. 读取 `references/rewrite-patterns.md`，把问题转成具体改写动作。
4. 如果项目涉及豫剧/河南/戏曲元素，同时结合 `yuju-opera-style`，避免把戏曲元素写成空泛符号。
5. 输出时先给诊断，再给改写；不要只评价不落稿。

## 标准输出

```text
审校结论：
剧情逻辑审校：
人物动机审校：
台词与去AI味：
节奏与留存衔接：
题材/风格一致性：
需保留的亮点：
高优先级修改：
改写稿：
后续交给留存 agent 的提醒：
```

## 质量规则

- 不另起新故事，不随意替换主角、时代背景或核心主题。
- 每个问题都要对应原文位置或具体剧情节点。
- 改写建议必须能被编剧直接执行：给动作、台词、镜头或段落改稿。
- 保留原剧本中有效的情绪、文化符号和人物关系，不做泛泛“高级化”。
- 不用低俗、歧视、猎奇或破坏题材尊严的方式提高刺激度。
