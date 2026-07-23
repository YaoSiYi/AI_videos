---
name: short-video-editing-rhythm
description: Use when Codex needs to design short-video editing rhythm, timeline, shot duration, cut points, beat sync, subtitle timing, retention checkpoints, pacing repair, Douyin/TikTok vertical video edit plans, or editing cue sheets. Trigger for 剪辑节奏, 剪辑点, 卡点, 时间线, 字幕节奏, 镜头时长, 完播节奏, 3秒Hook, 15秒留存, 30秒掉点, or edit decision list.
---

# Short Video Editing Rhythm

## 用途

把剧本、分镜、音频包和留存报告整理成短视频剪辑节奏方案。它不改写剧情，也不直接剪视频；它给出可执行的时间线、镜头时长、卡点、字幕点、静默点、留存复核和返修建议。

## 使用流程

1. 读取剧本、分镜包、音频包和留存报告，确定主冲突、情绪节点和关键声音点。
2. 读取 `references/timeline-schema.md`，生成逐镜头时间线和剪辑点。
3. 读取 `references/retention-editing.md`，复核 3 秒、15 秒、30 秒和结尾追看问题。
4. 如果输入有豫剧唱腔/锣鼓点，结合 `yuju-audio-soundscape` 做卡点与留白。
5. 输出必须能交给剪辑师、AI 视频合成流程或后续成片质检使用。

## 标准输出

```text
剪辑总目标：
节奏策略：
剪辑时间线：
镜头时长表：
卡点设计：
字幕节奏：
声音与画面同步：
留存节点复核：
节奏风险：
返修建议：
```

## 质量规则

- 不把所有镜头剪得一样快；节奏要有压迫、留白、爆点和回声。
- 3 秒内给出明确画面钩子或冲突钩子。
- 15 秒内让观众知道“谁被逼到什么选择”。
- 30 秒内必须有更高代价、反转或情绪升级。
- 高光唱词、枪托声、梆子停顿、锣鼓转烈这类声音点要和剪辑点绑定。
