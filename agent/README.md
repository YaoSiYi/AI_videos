# AI 短片 Agent 工具组

这是 `AI短片` 工作区里的本地命令行 agent 工具组。目前包含十三个协同入口：

项目级创作原则：任何短片、短剧、爆款拆解、热点选题、剧本、分镜、音频、剪辑、发布包装或复盘任务，都要先从人性底层逻辑切入，按“顶级心理咨询师 + 顶级自媒体运营师”的复合视角判断观众为什么点击、停留、评论、转发和追更。详细规则见项目根目录 [AGENTS.md](../AGENTS.md)。

- `python -m ai_short_agent.hotspot_cli`：热点/选题雷达 agent，读取 `hotspot-topic-radar`、`audience-retention-psychology` 和 `douyin-algorithm-radar` skill，筛选可创作选题池。
- `python -m ai_short_agent.orchestrator_cli`：AI 短片总控编排 agent，读取 `ai-short-orchestrator` skill，检查缺失材料并安排下一步。
- `python -m ai_short_agent.screenplay_cli`：中文微短剧剧本生成 agent，读取 `screenplay-master` skill。
- `python -m ai_short_agent.revision_cli`：剧本审校改稿 agent，读取 `screenplay-revision-editor`、`screenplay-master` 和 `yuju-opera-style` skill。
- `python -m ai_short_agent.retention_cli`：观众心理留存策略 agent，读取 `audience-retention-psychology` 和 `douyin-algorithm-radar` skill。
- `python -m ai_short_agent`：AI 短片导演 agent，读取剧本场景、豫剧 skill 和动作拆解 skill，生成导演包。
- `python -m ai_short_agent.color_style_cli`：剧本专属色调/美术风格色卡 agent，读取 `script-color-style-card`、`yuju-opera-style`、`visual-storyboard-prompter` 和 `visual-consistency-keeper` skill。
- `python -m ai_short_agent.storyboard_cli`：分镜视觉提示词 agent，读取 `visual-storyboard-prompter`、`action-line-sketch` 和 `yuju-opera-style` skill。
- `python -m ai_short_agent.consistency_cli`：角色/场景一致性 agent，读取 `visual-consistency-keeper`、`visual-storyboard-prompter` 和 `yuju-opera-style` skill。
- `python -m ai_short_agent.audio_cli`：音乐/音效/唱腔 agent，读取 `yuju-audio-soundscape`、`yuju-opera-style` 和 `visual-storyboard-prompter` skill。
- `python -m ai_short_agent.editing_cli`：剪辑节奏 agent，读取 `short-video-editing-rhythm`、`yuju-audio-soundscape` 和 `audience-retention-psychology` skill。
- `python -m ai_short_agent.publishing_cli`：发布包装 agent，读取 `publishing-psychology-packager`、`audience-retention-psychology` 和 `douyin-algorithm-radar` skill。
- `python -m ai_short_agent.fishing_cli`：AI 钓鱼闯关短剧 agent，读取 `screenplay-master` 和 `ai-fishing-short-drama` skill，生成单集脚本包。

安装入口脚本后也可以使用 `ai-hotspot-agent`、`ai-orchestrator-agent`、`ai-screenplay-agent`、`ai-revision-agent`、`ai-retention-agent`、`ai-short-agent`、`ai-color-style-agent`、`ai-storyboard-agent`、`ai-consistency-agent`、`ai-audio-agent`、`ai-editing-agent`、`ai-publishing-agent` 和 `ai-fishing-agent`，但在本项目里推荐直接使用 `python -m ...`，路径最稳定。

推荐流水线：

```text
热点/选题雷达 agent -> outputs/hotspot/选题雷达.md -> 剧本生成 agent 或 总控编排 agent
总控编排 agent -> 检查项目材料 -> 判断缺失环节 -> 安排下一步 agent
创意/需求 -> 剧本生成 agent -> docs/generated/剧本草案.md -> 剧本审校改稿 agent -> docs/generated/改稿包.md -> 留存策略 agent -> outputs/retention/留存报告.md -> 导演 agent -> outputs/导演包.md -> 色调/美术风格色卡 agent -> outputs/color-style/色卡.md -> 分镜视觉提示词 agent -> outputs/storyboard/分镜提示词包.md -> 角色/场景一致性 agent -> outputs/consistency/一致性控制包.md -> 音乐/音效/唱腔 agent -> outputs/audio/音频制作包.md -> 剪辑节奏 agent -> outputs/editing/剪辑节奏包.md -> 发布包装 agent -> outputs/publishing/发布包装包.md
钓鱼关卡/鱼种/平台目标 -> 钓鱼短剧 agent -> Gofishing/outputs/单集脚本包.md
```

## 安装

在项目根目录安装依赖：

```bash
python3 -m pip install -e agent
```

如果系统 Python 不允许全局安装，建议使用项目虚拟环境：

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e agent
```

如果要运行 `screenplay-master` 自带的剧本质量校验脚本，并生成情绪曲线图，需要额外安装可选依赖：

```bash
.venv/bin/python -m pip install -e "agent[validate]"
```

## 生成热点/选题雷达

本地预览提示词，不调用 API，也不外发来源材料：

```bash
cd agent
python3 -m ai_short_agent.hotspot_cli \
  --dry-run \
  --report-date 2026-07-05 \
  --platform 抖音 \
  --target-audience "18-35短剧用户" \
  --content-lane "豫剧短剧/河南文化/AI短片" \
  --project-goal "生成可交给剧本Agent的爆款选题池" \
  --topic "传统文化短剧升温" \
  --topic "方言内容出圈" \
  --output ../outputs/hotspot/hotspot-topic-radar-2026-07-05.dry-run.md
```

结合人工整理的热榜来源生成预览：

```bash
cd agent
python3 -m ai_short_agent.hotspot_cli \
  --dry-run \
  --report-date 2026-07-05 \
  --source-file ../docs/generated/hotspot-source-notes.md \
  --platform 抖音 \
  --target-audience "18-35短剧用户" \
  --content-lane "豫剧短剧/河南文化/AI短片" \
  --project-goal "生成可交给剧本Agent的爆款选题池" \
  --output ../outputs/hotspot/hotspot-topic-radar-2026-07-05.dry-run.md
```

真实生成热点/选题雷达：

```bash
cd agent
python3 -m ai_short_agent.hotspot_cli \
  --report-date 2026-07-05 \
  --source-file ../docs/generated/hotspot-source-notes.md \
  --platform 抖音 \
  --target-audience "18-35短剧用户" \
  --content-lane "豫剧短剧/河南文化/AI短片" \
  --project-goal "生成可交给剧本Agent的爆款选题池" \
  --output ../outputs/hotspot/hotspot-topic-radar-2026-07-05.md
```

热点/选题雷达 agent 会输出来源范围、热点候选池、爆款逻辑拆解、选题评分表、短剧/豫剧转化角度、平台与算法信号推断、风险分级、推荐优先级、可交给剧本 Agent 的提示词和核验备注。它不会编造热榜；没有来源的候选话题会被标记为“用户提供/待核验”。

## 生成总控编排计划

本地预览提示词，不调用 API，也不外发项目材料：

```bash
cd agent
python3 -m ai_short_agent.orchestrator_cli \
  --dry-run \
  --project-goal "完成第04场发布版" \
  --input ../docs/山河听见_完整剧本正文_v1.md \
  --scene 04 \
  --platform 抖音 \
  --target-audience "18-35短剧用户" \
  --output ../outputs/orchestration/scene-04-orchestration-plan.dry-run.md
```

真实生成总控编排计划：

```bash
cd agent
python3 -m ai_short_agent.orchestrator_cli \
  --project-goal "完成第04场发布版" \
  --input ../docs/山河听见_完整剧本正文_v1.md \
  --scene 04 \
  --platform 抖音 \
  --target-audience "18-35短剧用户" \
  --output ../outputs/orchestration/scene-04-orchestration-plan.md
```

总控编排 agent 会先扫描剧本、审校、留存、导演、分镜、一致性、音频、剪辑和发布包装包的状态，区分“已具备、仅有 dry-run、缺失”，再输出项目状态总览、缺失材料、下一步推荐、Agent 调用顺序、命令草案、协同交接说明、风险阻塞和人工确认点。

## 生成剧本专属色调/美术风格色卡

本地预览提示词，不调用 API，也不外发剧本或视觉参考：

```bash
cd agent
python3 -m ai_short_agent.color_style_cli \
  --dry-run \
  --input ../docs/山河听见_完整剧本正文_v2.0.md \
  --visual-ref ../docs/山河听见_角色设定图提示词_v1.md \
  --visual-ref ../docs/山河听见_场景设定图提示词_v1.md \
  --platform 抖音 \
  --target-use "AI视频/分镜/海报/发布封面" \
  --style-goal "克制悲壮、河南豫剧、电影感" \
  --output ../outputs/color-style/山河听见-color-style-card.dry-run.md
```

真实生成色卡：

```bash
cd agent
python3 -m ai_short_agent.color_style_cli \
  --input ../docs/山河听见_完整剧本正文_v2.0.md \
  --visual-ref ../docs/山河听见_角色设定图提示词_v1.md \
  --visual-ref ../docs/山河听见_场景设定图提示词_v1.md \
  --platform 抖音 \
  --target-use "AI视频/分镜/海报/发布封面" \
  --style-goal "克制悲壮、河南豫剧、电影感" \
  --output ../outputs/color-style/山河听见-color-style-card.md
```

色调/美术风格色卡 agent 会输出人性情绪切入、审美总纲、剧本专属色卡、主色/辅色/强调色、禁用色、场景色彩弧线、角色/服装/道具色彩规则、光影/材质/颗粒、AI 视觉提示词和下游 Agent 交接规则。

## 生成剧本草案

本地预览提示词，不调用 API：

```bash
cd agent
python3 -m ai_short_agent.screenplay_cli \
  --dry-run \
  --prompt "写一个河南豫剧题材1分钟短剧，主题是战火中戏台上的誓言" \
  --mode 极速 \
  --platform 抖音 \
  --deliverable 单集剧本 \
  --output ../docs/generated/screenplay-draft.dry-run.md
```

真实生成剧本草案：

```bash
cd agent
python3 -m ai_short_agent.screenplay_cli \
  --prompt "写一个河南豫剧题材1分钟短剧，主题是战火中戏台上的誓言" \
  --mode 极速 \
  --platform 抖音 \
  --deliverable 单集剧本 \
  --output ../docs/generated/screenplay-draft.md
```

## 生成剧本审校改稿包

本地预览提示词，不调用 API，也不外发剧本文本：

```bash
cd agent
python3 -m ai_short_agent.revision_cli \
  --dry-run \
  --input ../docs/山河听见_完整剧本正文_v1.md \
  --scene 04 \
  --platform 抖音 \
  --revision-mode 精修 \
  --output ../docs/generated/scene-04-revision-pack.dry-run.md
```

结合留存报告做返修预览：

```bash
cd agent
python3 -m ai_short_agent.revision_cli \
  --dry-run \
  --input ../docs/山河听见_完整剧本正文_v1.md \
  --scene 04 \
  --retention-report ../outputs/retention/scene-04-retention-report.md \
  --platform 抖音 \
  --revision-mode 精修 \
  --output ../docs/generated/scene-04-revision-pack.dry-run.md
```

真实生成剧本审校改稿包：

```bash
cd agent
python3 -m ai_short_agent.revision_cli \
  --input ../docs/山河听见_完整剧本正文_v1.md \
  --scene 04 \
  --platform 抖音 \
  --revision-mode 精修 \
  --output ../docs/generated/scene-04-revision-pack.md
```

审校改稿 agent 会输出剧情逻辑、人物动机、台词去 AI 味、节奏与留存衔接、题材/风格一致性、保留亮点、高优先级修改和改写稿。

## 生成留存策略报告

本地预览提示词，不调用 API，也不外发剧本文本：

```bash
cd agent
python3 -m ai_short_agent.retention_cli \
  --dry-run \
  --input ../docs/山河听见_完整剧本正文_v1.md \
  --scene 04 \
  --platform 抖音 \
  --target-audience "18-35短剧用户" \
  --goal "提高完播、评论和转发" \
  --output ../outputs/retention/scene-04-retention-report.dry-run.md
```

真实生成留存策略报告：

```bash
cd agent
python3 -m ai_short_agent.retention_cli \
  --input ../docs/山河听见_完整剧本正文_v1.md \
  --scene 04 \
  --platform 抖音 \
  --target-audience "18-35短剧用户" \
  --goal "提高完播、评论和转发" \
  --output ../outputs/retention/scene-04-retention-report.md
```

留存策略 agent 会输出观众预期心理、3 秒 Hook、15 秒留存点、30 秒掉点风险、情绪曲线、互动触发点、平台推荐信号、搜索关键词和 A/B 开头方案。报告适合作为剧本修改和导演包生成前的诊断层。

## 生成导演包

为第 04 场生成导演包：

```bash
cd agent
python3 -m ai_short_agent --scene 04 --input ../docs/山河听见_完整剧本正文_v1.md --output ../outputs/scene-04-director-pack.md
```

命令会从环境变量或项目 `.env.local` 中读取 `OPENAI_API_KEY`。

## 导演包本地预览

只预览本地组装好的提示词，不调用 API，也不外发剧本文本：

```bash
cd agent
python3 -m ai_short_agent --dry-run --scene 04 --input ../docs/山河听见_完整剧本正文_v1.md --output ../outputs/scene-04-director-pack.dry-run.md
```

## 生成分镜视觉提示词包

本地预览提示词，不调用 API，也不外发剧本或导演包：

```bash
cd agent
python3 -m ai_short_agent.storyboard_cli \
  --dry-run \
  --input ../docs/山河听见_完整剧本正文_v1.md \
  --scene 04 \
  --director-pack ../outputs/scene-04-director-pack.md \
  --target-tool 可灵 \
  --aspect-ratio 9:16 \
  --visual-style "抗战时期豫剧舞台电影感" \
  --output ../outputs/storyboard/scene-04-storyboard-pack.dry-run.md
```

真实生成分镜视觉提示词包：

```bash
cd agent
python3 -m ai_short_agent.storyboard_cli \
  --input ../docs/山河听见_完整剧本正文_v1.md \
  --scene 04 \
  --director-pack ../outputs/scene-04-director-pack.md \
  --target-tool 可灵 \
  --aspect-ratio 9:16 \
  --visual-style "抗战时期豫剧舞台电影感" \
  --output ../outputs/storyboard/scene-04-storyboard-pack.md
```

分镜视觉提示词 agent 会输出统一视觉设定、角色一致性提示词、场景一致性提示词、镜头表、逐镜头提示词、英文视觉提示词、运动/运镜提示词、负面提示词和工具适配建议。

## 生成角色/场景一致性控制包

本地预览提示词，不调用 API，也不外发剧本、分镜包或参考资料：

```bash
cd agent
python3 -m ai_short_agent.consistency_cli \
  --dry-run \
  --input ../docs/山河听见_完整剧本正文_v1.md \
  --scene 04 \
  --storyboard-pack ../outputs/storyboard/scene-04-storyboard-pack.md \
  --character-ref ../docs/山河听见_角色设定图提示词_v1.md \
  --scene-ref ../docs/山河听见_场景设定图提示词_v1.md \
  --target-tool 可灵 \
  --aspect-ratio 9:16 \
  --output ../outputs/consistency/scene-04-consistency-pack.dry-run.md
```

真实生成角色/场景一致性控制包：

```bash
cd agent
python3 -m ai_short_agent.consistency_cli \
  --input ../docs/山河听见_完整剧本正文_v1.md \
  --scene 04 \
  --storyboard-pack ../outputs/storyboard/scene-04-storyboard-pack.md \
  --character-ref ../docs/山河听见_角色设定图提示词_v1.md \
  --scene-ref ../docs/山河听见_场景设定图提示词_v1.md \
  --target-tool 可灵 \
  --aspect-ratio 9:16 \
  --output ../outputs/consistency/scene-04-consistency-pack.md
```

角色/场景一致性 agent 会输出角色视觉档案、场景视觉档案、服装/道具锁定、逐镜头一致性检查、漂移风险清单、统一正向提示词、统一负面提示词、返修提示词和待补参考图。

## 生成音乐/音效/唱腔包

本地预览提示词，不调用 API，也不外发剧本、分镜包、一致性包或音频参考：

```bash
cd agent
python3 -m ai_short_agent.audio_cli \
  --dry-run \
  --input ../docs/山河听见_完整剧本正文_v1.md \
  --scene 04 \
  --storyboard-pack ../outputs/storyboard/scene-04-storyboard-pack.md \
  --consistency-pack ../outputs/consistency/scene-04-consistency-pack.md \
  --audio-ref ../docs/山河听见_音效与剪辑节奏表_v1.md \
  --platform 抖音 \
  --duration 60秒 \
  --audio-style "豫剧悲壮电影感" \
  --output ../outputs/audio/scene-04-audio-pack.dry-run.md
```

真实生成音乐/音效/唱腔包：

```bash
cd agent
python3 -m ai_short_agent.audio_cli \
  --input ../docs/山河听见_完整剧本正文_v1.md \
  --scene 04 \
  --storyboard-pack ../outputs/storyboard/scene-04-storyboard-pack.md \
  --consistency-pack ../outputs/consistency/scene-04-consistency-pack.md \
  --audio-ref ../docs/山河听见_音效与剪辑节奏表_v1.md \
  --platform 抖音 \
  --duration 60秒 \
  --audio-style "豫剧悲壮电影感" \
  --output ../outputs/audio/scene-04-audio-pack.md
```

音乐/音效/唱腔 agent 会输出声音总目标、唱腔/板式设计、锣鼓点、情绪音乐 Cue 表、逐镜头音效表、环境声设计、AI 音乐提示词、AI 音效提示词、混音与剪辑提醒。

## 生成剪辑节奏包

本地预览提示词，不调用 API，也不外发剧本、分镜包、音频包或留存报告：

```bash
cd agent
python3 -m ai_short_agent.editing_cli \
  --dry-run \
  --input ../docs/山河听见_完整剧本正文_v1.md \
  --scene 04 \
  --storyboard-pack ../outputs/storyboard/scene-04-storyboard-pack.md \
  --audio-pack ../outputs/audio/scene-04-audio-pack.md \
  --retention-report ../outputs/retention/scene-04-retention-report.md \
  --platform 抖音 \
  --duration 60秒 \
  --pace-style "紧凑悲壮" \
  --output ../outputs/editing/scene-04-editing-pack.dry-run.md
```

真实生成剪辑节奏包：

```bash
cd agent
python3 -m ai_short_agent.editing_cli \
  --input ../docs/山河听见_完整剧本正文_v1.md \
  --scene 04 \
  --storyboard-pack ../outputs/storyboard/scene-04-storyboard-pack.md \
  --audio-pack ../outputs/audio/scene-04-audio-pack.md \
  --retention-report ../outputs/retention/scene-04-retention-report.md \
  --platform 抖音 \
  --duration 60秒 \
  --pace-style "紧凑悲壮" \
  --output ../outputs/editing/scene-04-editing-pack.md
```

剪辑节奏 agent 会输出剪辑总目标、节奏策略、剪辑时间线、镜头时长表、卡点设计、字幕节奏、声音与画面同步、留存节点复核、节奏风险和返修建议。

## 生成发布包装包

本地预览提示词，不调用 API，也不外发剧本、剪辑包或留存报告：

```bash
cd agent
python3 -m ai_short_agent.publishing_cli \
  --dry-run \
  --input ../docs/山河听见_完整剧本正文_v1.md \
  --scene 04 \
  --editing-pack ../outputs/editing/scene-04-editing-pack.md \
  --retention-report ../outputs/retention/scene-04-retention-report.md \
  --platform 抖音 \
  --target-audience "18-35短剧用户" \
  --publish-goal "提高点击、评论和转发" \
  --package-style "悲壮热血" \
  --output ../outputs/publishing/scene-04-publishing-pack.dry-run.md
```

真实生成发布包装包：

```bash
cd agent
python3 -m ai_short_agent.publishing_cli \
  --input ../docs/山河听见_完整剧本正文_v1.md \
  --scene 04 \
  --editing-pack ../outputs/editing/scene-04-editing-pack.md \
  --retention-report ../outputs/retention/scene-04-retention-report.md \
  --platform 抖音 \
  --target-audience "18-35短剧用户" \
  --publish-goal "提高点击、评论和转发" \
  --package-style "悲壮热血" \
  --output ../outputs/publishing/scene-04-publishing-pack.md
```

发布包装 agent 会从内容心理分析角度输出发布定位、观众点击心理判断、标题方案、封面文案、简介/正文文案、话题标签、搜索关键词、置顶评论、评论区引导、A/B 发布版本、平台风险提醒和发布后复盘指标。

## 生成 AI 钓鱼单集脚本包

本地预览提示词，不调用 API：

```bash
cd agent
python3 -m ai_short_agent.fishing_cli \
  --dry-run \
  --level 002 \
  --target-fish 鳄雀鳝 \
  --water-area 沼泽禁区 \
  --duration 60秒 \
  --platform 抖音 \
  --tone 危险,紧张,轻喜剧 \
  --output ../Gofishing/outputs/episode-002.dry-run.md
```

真实生成单集脚本包：

```bash
cd agent
python3 -m ai_short_agent.fishing_cli \
  --level 002 \
  --target-fish 鳄雀鳝 \
  --water-area 沼泽禁区 \
  --duration 60秒 \
  --platform 抖音 \
  --tone 危险,紧张,轻喜剧 \
  --output ../Gofishing/outputs/episode-002.md
```
