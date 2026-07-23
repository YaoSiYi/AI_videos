---
name: yuju-opera-style
description: Use when Codex needs to turn a story scene, character, movement, music direction, image prompt, or AI short-video prompt into Henan Yuju opera style. Trigger for 豫剧, 河南戏, 河南梆子, Yu opera, Yuju, opera-style short videos, 唱腔, 念白, 身段, 台步, 亮相, 水袖, 锣鼓, 板式, 伴奏, 生旦净末丑, 戏曲服装, 戏曲妆面, 舞台化镜头, or culturally grounded Henan opera visual/audio direction.
---

# 豫剧风格导演

## 用途

把场景、人物、动作、配乐方向或 AI 图像/视频提示词，转成有文化根基的豫剧导演方案。输出要能服务 AI 短片创作：可用于提示词、分镜、音乐设计、服化道方向和动作参考。

不要把豫剧当成泛泛的“中国戏曲”滤镜。默认保持河南地域气质、强叙事情绪、明亮直接的声腔力量，以及程式化但服务剧情的舞台身段。

## 核心流程

1. 先判断戏剧功能：离别、控诉、立誓、思乡、喜剧缓冲、战场气、堂审、乡村生活、祖辈/精神回响等。
2. 再选择需要读取的豫剧维度：
   - 唱腔、念白、情绪表达：读取 `references/vocal-style.md`。
   - 身段、台步、水袖、转身、眼神和动作节拍：读取 `references/movement.md`。
   - 伴奏、节奏、锣鼓点和声音气氛：读取 `references/music.md`。
   - 行当、服装、妆面、头饰和色彩逻辑：读取 `references/roles-costume.md`。
   - AI 图像/视频提示词、镜头、舞台空间和灯光：读取 `references/visual-language.md`。
   - 涉及公开发布、喜剧、商业、文化敏感内容时：最终前读取 `references/safety-authenticity.md`。
3. 只输出任务需要的栏目。完整 AI 短片导演包可使用下方标准格式。
4. 最后检查结果是否像河南豫剧，而不是泛戏曲、京剧、黄梅戏、秦腔、古装玄幻或空泛“中国舞台”。

## 标准输出

完整场景转译时，建议输出：

```text
豫剧风格定位：
行当与人物方向：
唱腔/念白方向：
身段动作建议：
服装妆面建议：
配乐锣鼓建议：
镜头与舞台视觉：
AI video prompt：
需要避免：
```

较短任务只输出有用部分，语言保持具体可执行。

## 和其他 Skill 配合

- 用户需要把豫剧身段转成动作拆解图、pose reference、红蓝箭头或分镜动作图时，在本 skill 之后使用 `action-line-sketch`。
- 来源是真人训练、舞蹈、表演或运动视频，需要人体关键点时，先使用 `pose-analysis`。
- 来源是线上视频或字幕时，先使用视频下载或字幕工具，再进入本 skill。

## 提示词规则

- 直接点明风格：`河南豫剧`、`河南梆子风格` 或 `Henan Yuju opera`。
- 写清感官细节：起声力度、锣鼓点、台步、袖线、转头、服装轮廓、妆面重点、舞台光线。
- 风格选择必须服务剧情情绪，不要堆装饰性戏曲元素。
- 英文 AI prompt 可以保留关键中文术语，并用短英文解释。
- 不确定某个术语是否属于豫剧时，写成谨慎选项，不要当作事实断言。

## 质量检查

最终前确认：

- 至少包含一个具体的豫剧声腔、身段、配乐、服化道或舞台提示。
- 没有退化成泛泛的“Chinese opera”。
- 行当和服化道符合角色身份、年龄、情绪和场景功能。
- 喜剧不依赖嘲笑河南人、方言、贫穷、农村身份、性别或戏曲从业者。
- AI 提示词能指导画面和声音执行，不只是氛围词。
