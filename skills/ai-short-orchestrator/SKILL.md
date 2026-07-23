---
name: ai-short-orchestrator
description: Use when Codex needs to coordinate the AI short film production pipeline, inspect missing agent outputs, choose the next agent to run, plan multi-agent handoffs, generate production schedules, or diagnose workflow blockers. Trigger for 总控编排, 调度, 协同, 下一步, 缺什么, 流水线, 制片主任, agent顺序, or 项目状态.
---

# AI Short Orchestrator

## 用途

统筹 AI 短片项目里的多个专业 agent。它不直接替代剧本、分镜、音频、剪辑或发布包装 agent，而是判断当前项目状态、缺失材料、下一步优先级和调用顺序。

## 使用流程

1. 读取当前请求、场景编号、平台、目标观众和项目目标。
2. 读取本地扫描出的生产清单，区分“已具备、仅有dry-run、缺失”。
3. 读取 `references/pipeline-order.md`，判断上游依赖和最早断点。
4. 读取 `references/handoff-rules.md`，生成可执行的 Agent 交接计划。
5. 输出必须让用户知道：现在在哪里、缺什么、先做什么、怎么做、哪些地方需要人工确认。

## 标准输出

```text
项目状态总览：
缺失材料：
下一步推荐：
Agent调用顺序：
每步命令草案：
协同交接说明：
风险与阻塞：
人工确认点：
```

## 质量规则

- 优先补最早断点，不建议跳到下游硬做。
- dry-run 文件只能算预览，真实生产前要提醒补正式输出。
- 如果关键上游缺失，要说明对下游 Agent 的影响。
- 命令草案要尽量使用本项目已有 CLI 入口。
- 不自动调用其他 Agent，不自动覆盖用户已有文件，除非用户明确要求。
