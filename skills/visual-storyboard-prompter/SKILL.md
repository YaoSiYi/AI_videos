---
name: visual-storyboard-prompter
description: Use when Codex needs to turn scripts, director packs, scene descriptions, or action notes into storyboard shot lists, AI video prompts, image prompts, camera prompts, motion prompts, negative prompts, character consistency prompts, scene consistency prompts, or production-ready visual prompt packs. Trigger for 分镜, 视觉提示词, AI视频提示词, 镜头表, shot list, 可灵, 即梦, Runway, Midjourney, 角色一致性, 场景一致性, 运镜, or prompt pack.
---

# Visual Storyboard Prompter

## 用途

把剧本、导演包和动作描述转成 AI 视频/图像工具可用的分镜与视觉提示词。它不改写剧情，重点是把已有内容拆成可生产的镜头、画面、运动和一致性约束。

## 使用流程

1. 判断输入：剧本文本、单场文本、导演包、角色设定、场景设定，或混合素材。
2. 读取 `references/shot-list-schema.md`，按镜头编号、时长、景别、机位、动作、画面目标拆分。
3. 读取 `references/ai-video-prompt-patterns.md`，为目标工具生成中文/英文视觉提示词、运动提示词和负面提示词。
4. 如果涉及戏曲/豫剧身段，同时结合 `action-line-sketch` 和 `yuju-opera-style`。
5. 输出要能直接交给 AI 视频工具或图像工具，不只写抽象审美词。

## 标准输出

```text
制作目标：
统一视觉设定：
角色一致性提示词：
场景一致性提示词：
镜头表：
逐镜头提示词：
英文视觉提示词：
运动/运镜提示词：
负面提示词：
工具适配建议：
待补素材：
```

## 质量规则

- 每个镜头只表达一个主要动作或情绪变化。
- 提示词必须包含主体、动作、环境、服装/道具、光线、镜头、风格和画幅。
- 人物一致性优先于炫技运镜；不要每镜头随意换服装、年龄、脸型和时代质感。
- 戏曲动作要具体到水袖、亮相、台步、枪花、锣鼓点或身段节奏。
- 负面提示词要约束变脸、手指错误、字幕水印、穿帮、时代错乱和画面污染。
