---
name: action-line-sketch
description: Use when 用户想把 movement, pose, dance, sports, fight, gesture, performance video frames 转成黑白动作拆解图 action breakdown sheet，带 red/blue arrows、pose landmarks，用于动作复刻、分镜 storyboard planning 或 AI video prompting.
---

# Action Line Sketch

## 用途

把视频关键帧或 pose landmarks 转成动作参考图。默认视觉语言是：白底、黑色人体线稿、红色主动作箭头、蓝色辅助/重心转移箭头。

## 和现有 Skill 配合

- 视频来自线上链接、需要先下载时，先用 `video-transcript-downloader`。
- 需要抽帧、裁剪片段、检查时长时，先用 `remotion-best-practices` 或 FFmpeg。
- 需要从训练、舞蹈、运动、表演视频中提取人体关键点时，先用 `pose-analysis`。
- 当 keyframes 和 pose landmarks 已经准备好，或用户明确要视觉化动作拆解图时，再用这个 skill。

## 核心流程

1. 收集或生成关键帧 keyframes。
2. 准备 pose landmarks JSON。
3. 生成 action sheet：

```bash
python3 scripts/video_to_action_sheet.py \
  --frames-dir /path/to/frames \
  --pose-json /path/to/pose.json \
  --output-dir /path/to/action-line-output
```

4. 检查 `action_sheet.png` 是否清楚可读。
5. 写 AI image/video prompts 时，参考 `motion_summary.json` 和 `action_prompt.md`。

## 输入 Pose JSON 格式

脚本接受这种结构：

```json
{
  "frames": [
    {
      "frame": "frame_000.png",
      "landmarks": {
        "left_shoulder": [120, 80],
        "right_shoulder": [180, 80],
        "right_wrist": [210, 130]
      }
    }
  ]
}
```

landmarks 也可以是带 `x` 和 `y` 的对象。坐标建议使用源帧的 pixel-space。

## 视觉规则

用户关心图面风格时，读取 `references/visual-style.md`。需要判断红蓝箭头含义时，读取 `references/motion-arrows.md`。需要把结果转成 AI video prompts 时，读取 `references/prompt-output.md`。

## 输出

- `action_sheet.png`：多宫格黑色线稿动作拆解图。
- `motion_summary.json`：主动作/辅助动作检测摘要。
- `action_prompt.md`：把动作图作为 motion reference 使用的提示词起稿。

## 当前限制

- 当前脚本需要已有抽样帧和 pose JSON，还不会自己直接跑 MediaPipe。
- 第一版输出清晰的 skeleton / line diagram。完整人体轮廓线稿是后续增强项。
- 多人场景需要先拆出独立 pose tracks，否则动作图容易混乱。
