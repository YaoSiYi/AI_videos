# AI 短片导演 Agent 实施计划

> **给 agentic workers 的说明：** REQUIRED SUB-SKILL: 使用 superpowers:subagent-driven-development（推荐）或 superpowers:executing-plans 按任务执行。本计划使用 checkbox（`- [ ]`）跟踪步骤。

**目标：** 搭建一个本地命令行导演 agent，把指定编号的剧本场景转成 Markdown AI 短片导演包。

**架构：** 在 `agent/ai_short_agent/` 下使用小型 Python 包实现。文件解析和上下文组装保持纯本地、可测试；OpenAI Agents SDK 调用集中隔离在 `agent.py`。

**技术栈：** Python 3.11+、标准库 CLI 和 unittest、`openai-agents`。

---

### 任务 1：确定性上下文加载器

**文件：**
- 创建：`agent/tests/test_context_loader.py`
- 创建：`agent/ai_short_agent/context_loader.py`
- 创建：`agent/ai_short_agent/__init__.py`

- [x] **步骤 1：先写场景抽取和 skill 加载的失败测试**

覆盖内容：

- 能从 Markdown 剧本中只抽取指定编号分场。
- 支持 `4` 和 `04` 两种编号输入。
- 找不到场景时抛出清晰错误。
- 能加载指定 skill 的 `SKILL.md` 和 `references/*.md`。

- [x] **步骤 2：运行测试确认失败**

命令：

```bash
PYTHONPATH=agent python3 -m unittest agent.tests.test_context_loader -v
```

预期：实现文件尚未存在时导入失败。

- [x] **步骤 3：实现上下文加载器**

核心接口：

```python
class SceneNotFoundError(ValueError):
    pass


def normalize_scene_number(scene: str) -> str:
    ...


def extract_scene(markdown: str, scene: str) -> str:
    ...


def load_skill_context(project_root: Path, skill_names: Sequence[str]) -> str:
    ...
```

- [x] **步骤 4：运行测试确认通过**

命令：

```bash
PYTHONPATH=agent python3 -m unittest agent.tests.test_context_loader -v
```

### 任务 2：提示词组装

**文件：**
- 创建：`agent/tests/test_prompts.py`
- 创建：`agent/ai_short_agent/prompts.py`

- [x] **步骤 1：先写提示词测试**

覆盖内容：

- 用户提示词包含场景编号、场景原文、skill 资料和固定输出栏目。
- 系统指令明确要求 Markdown、河南豫剧、避免泛戏曲化。

- [x] **步骤 2：运行测试确认失败**

命令：

```bash
PYTHONPATH=agent python3 -m unittest agent.tests.test_prompts -v
```

- [x] **步骤 3：实现提示词组装**

提示词函数只返回字符串，不调用 API。

- [x] **步骤 4：运行提示词测试**

命令：

```bash
PYTHONPATH=agent python3 -m unittest agent.tests.test_prompts -v
```

### 任务 3：Agent Runner 和 CLI

**文件：**
- 创建：`agent/tests/test_agent_cli.py`
- 创建：`agent/ai_short_agent/agent.py`
- 创建：`agent/ai_short_agent/cli.py`
- 创建：`agent/ai_short_agent/__main__.py`
- 创建：`agent/pyproject.toml`
- 创建：`agent/README.md`

- [x] **步骤 1：先写 mock 生成、输出路径和 dry-run 测试**

覆盖内容：

- `generate_director_pack` 可以使用注入 runner，测试时不调用真实 API。
- 默认输出路径按场景编号生成。
- `.env.local` 可以加载 `OPENAI_API_KEY`，测试不打印密钥。
- `--dry-run` 能输出本地组装好的提示词。
- 从 `agent/` 目录运行时，`../docs/...` 和 `../outputs/...` 路径按当前目录正确解析。

- [x] **步骤 2：运行测试确认失败**

命令：

```bash
PYTHONPATH=agent python3 -m unittest agent.tests.test_agent_cli -v
```

- [x] **步骤 3：实现 agent 和 CLI**

`openai-agents` 的导入放在 live runner 内部，保证本地测试不依赖真实 SDK。

- [x] **步骤 4：运行全部本地测试**

命令：

```bash
PYTHONPATH=agent python3 -m unittest discover -s agent/tests -v
```

### 任务 4：依赖安装和 smoke test

**文件：**
- 修改：`agent/pyproject.toml`
- 创建：`outputs/scene-04-director-pack.dry-run.md`
- 待用户批准后创建：`outputs/scene-04-director-pack.md`

- [x] **步骤 1：安装依赖**

系统 Python 禁止全局安装包，因此使用项目虚拟环境：

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e agent
```

- [x] **步骤 2：运行本地 dry-run**

命令：

```bash
cd agent && ../.venv/bin/python -m ai_short_agent --dry-run --scene 04 --input ../docs/山河听见_完整剧本正文_v1.md --output ../outputs/scene-04-director-pack.dry-run.md
```

结果：命令退出 0，并写入 `outputs/scene-04-director-pack.dry-run.md`。

- [ ] **步骤 3：运行 live smoke test**

live 生成会把第 04 场剧本文本和本地 skill 内容发送到 OpenAI。需要用户明确批准后再执行：

```bash
cd agent && ../.venv/bin/python -m ai_short_agent --scene 04 --input ../docs/山河听见_完整剧本正文_v1.md --output ../outputs/scene-04-director-pack.md
```

- [ ] **步骤 4：检查 live 输出**

命令：

```bash
sed -n '1,180p' outputs/scene-04-director-pack.md
```

预期：输出包含固定导演包栏目，并且有第 04 场相关的豫剧、镜头和动作拆解建议。
