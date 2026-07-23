# AI 视频提示词模式

## 中文提示词模板

```text
画幅/风格，时代地点，主体人物外观，服装道具，正在进行的动作，表情与情绪，环境细节，光线，景别与机位，镜头运动，画面质感，一致性约束
```

## 英文提示词模板

```text
vertical cinematic shot, era and location, main character appearance, costume and props, visible action, facial emotion, environment details, lighting, shot size and camera angle, camera movement, film texture, consistency constraints
```

## 运动提示词

- 简单动作：slow push in, subtle handheld, locked-off camera, gentle pan。
- 强情绪：low angle push in, quick cut, sharp drum-hit timing。
- 戏曲动作：water sleeves unfurl, stylized opera stance, spear tassel flick, precise stage step。
- 人群压迫：static wide shot, crowd frozen, soldiers framing the stage。

## 负面提示词

```text
face changes, inconsistent costume, modern objects, wrong era, extra fingers, deformed hands, unreadable text, random subtitles, watermark, logo, overexposed, blurry face, duplicate character, plastic skin, cheap cosplay, messy background
```

## 工具适配

- 可灵/即梦：强调短镜头动作、主体稳定、镜头运动不要过复杂。
- Runway：强调 cinematic camera language、temporal consistency、motion clarity。
- Midjourney：更适合生成角色定妆图、场景基准图、关键帧。
- 通用输出要同时给中文和英文版本，便于跨工具使用。
