# Agent 交接规则

## 交接原则

- 每个 Agent 只负责自己的专业输出，总控只负责排序、检查和拆任务。
- 上游输出变化后，要提示下游包可能需要重跑。
- 对用户已有文件保持谨慎，不默认覆盖正式文件。
- 对 dry-run 输出要明确标注“本地预览，不代表真实生成结果”。

## 常用 CLI 入口

- 剧本生成：`python3 -m ai_short_agent.screenplay_cli`
- 剧本审校：`python3 -m ai_short_agent.revision_cli`
- 留存策略：`python3 -m ai_short_agent.retention_cli`
- 导演包：`python3 -m ai_short_agent`
- 分镜视觉：`python3 -m ai_short_agent.storyboard_cli`
- 一致性控制：`python3 -m ai_short_agent.consistency_cli`
- 音乐音效唱腔：`python3 -m ai_short_agent.audio_cli`
- 剪辑节奏：`python3 -m ai_short_agent.editing_cli`
- 发布包装：`python3 -m ai_short_agent.publishing_cli`
- 总控编排：`python3 -m ai_short_agent.orchestrator_cli`

## 命令草案规则

- 命令草案优先使用 `--dry-run`，除非用户要求真实调用。
- 场景型任务要带 `--scene`、`--input` 和明确输出路径。
- 下游命令要引用上游包路径。
- 如果缺少上游路径，用占位说明而不是编造文件。
