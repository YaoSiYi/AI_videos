---
name: yuju-audio-soundscape
description: Use when Codex needs to design music, sound effects, Yu opera vocal style, Henan opera singing cues, percussion, gong-drum patterns, soundscape, cue sheets, AI music prompts, AI sound effect prompts, voiceover timing, mix notes, or audio production packs for AI short films. Trigger for 音乐, 音效, 唱腔, 豫剧唱腔, 锣鼓点, 梆子, 声音设计, 配乐, 音频提示词, AI音乐, AI音效, or cue sheet.
---

# Yuju Audio Soundscape

## 用途

为 AI 短片生成音乐、音效、豫剧唱腔和声音节奏设计。它不改写剧情，专门把剧本、分镜、导演意图和一致性控制转成可制作的音频 cue、音效表、唱腔提示词和 AI 音乐/音效提示词。

## 使用流程

1. 读取剧本、分镜包、一致性包和可选音效参考，确认场景情绪、动作节点和镜头节奏。
2. 读取 `references/yuju-vocal-cues.md`，设计唱腔、板式、锣鼓点和戏曲声音元素。
3. 读取 `references/sound-design-schema.md`，输出逐镜头音效表、音乐 cue 和混音提醒。
4. 如果项目涉及豫剧/河南/戏台元素，同时结合 `yuju-opera-style`，避免把戏曲声音写成泛化“中国风”。
5. 输出要能交给 AI 音乐工具、音效工具、剪辑师或后期混音继续制作。

## 标准输出

```text
声音总目标：
唱腔/板式设计：
锣鼓点与戏曲打击乐：
情绪音乐Cue表：
逐镜头音效表：
环境声设计：
AI音乐提示词：
AI音效提示词：
混音与剪辑提醒：
待补录/待生成素材：
```

## 质量规则

- 声音必须服务剧情节点和情绪转折，不堆砌“史诗感”“国风感”等空词。
- 豫剧元素要具体到唱腔、板式、梆子、锣鼓、拖腔、亮相点或身段节奏。
- 音效必须可听见、可剪辑、可定位：枪托声、布条风声、袖声、脚步、人群屏息、梆子停顿。
- 不把战争苦难写成廉价刺激音效；保持题材尊重和情绪克制。
- AI 音乐提示词要包含速度、情绪、乐器、声场、禁用元素和时长。
