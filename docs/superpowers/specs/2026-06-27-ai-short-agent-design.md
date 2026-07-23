# AI 短片导演 Agent 设计说明

## 目标

搭建一个轻量的本地命令行导演 agent，用于当前 AI 短片项目。第一版把 `docs/` 中的单个剧本场景转成 Markdown 导演包，内容包括豫剧风格定位、镜头语言、声音设计、服化道建议、AI video prompt 和动作拆解任务。

## 范围

这个 agent 只在本地命令行运行。它读取项目文件，调用 OpenAI Agents SDK，并把结果写入 `outputs/` 下的 Markdown 文件。

第一版不做网页界面，不部署服务，不生成图片或视频，不运行 pose 分析，也不做多 agent 协作。

## 架构

项目在 `agent/ai_short_agent/` 下新增一个小型 Python 包。

- `context_loader.py`：从 Markdown 剧本中抽取指定编号的分场，并加载本地 skill 资料。
- `prompts.py`：组装稳定的导演 agent 指令和用户提示词。
- `agent.py`：创建并运行 OpenAI Agents SDK agent。
- `cli.py`：处理命令行参数、加载本地 `.env.local`、解析输出路径并写文件。

本地 skill 仍然作为可复用知识层：

- `skills/yuju-opera-style/`：提供豫剧唱腔、身段、配乐、服化道和视觉风格指导。
- `skills/action-line-sketch/`：提供动作拆解和动作线稿任务说明。

## 命令约定

基础命令：

```bash
python -m ai_short_agent --scene 04
```

常用选项：

```bash
python -m ai_short_agent --input docs/山河听见_完整剧本正文_v1.md --scene 04
python -m ai_short_agent --scene 04 --output outputs/scene-04-director-pack.md
python -m ai_short_agent --scene 04 --model gpt-5.4-mini
python -m ai_short_agent --dry-run --scene 04
```

## 输出约定

生成的 Markdown 导演包应包含：

```text
场景摘要：
导演意图：
豫剧风格定位：
行当与人物方向：
唱腔/念白方向：
身段动作建议：
服装妆面建议：
配乐锣鼓建议：
镜头与舞台视觉：
AI video prompt：
动作拆解任务：
需要避免：
```

## 错误处理

- 剧本文件不存在时，CLI 输出清晰错误。
- 场景编号不存在时，CLI 输出缺失的场景编号。
- 缺少 `OPENAI_API_KEY` 时，CLI 提醒需要环境变量或项目 `.env.local`。
- 缺少 `openai-agents` 依赖时，CLI 提醒先安装项目依赖。

## 验证

自动化测试覆盖确定性的本地行为：场景抽取、skill 加载、提示词组装、输出路径生成、mock agent 执行。真实 live smoke test 只在依赖、API key 和用户明确批准外发场景内容后运行。
