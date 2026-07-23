# AI Fishing Agent Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a reusable AI fishing short-drama skill and a local CLI entry that generates fishing episode packs.

**Architecture:** Reuse the existing `ai_short_agent` package pattern. The new fishing CLI loads `screenplay-master` plus `ai-fishing-short-drama`, builds a fishing-specific prompt, and writes Markdown output or a dry-run preview.

**Tech Stack:** Python 3.11+, unittest, local Markdown skills, OpenAI Agents SDK through the existing runner pattern.

---

### Task 1: Fishing CLI Behavior

**Files:**
- Create: `agent/tests/test_fishing_agent_cli.py`
- Create: `agent/ai_short_agent/fishing_prompts.py`
- Create: `agent/ai_short_agent/fishing_agent.py`
- Create: `agent/ai_short_agent/fishing_cli.py`
- Modify: `agent/pyproject.toml`

- [ ] **Step 1: Write failing tests**

Cover prompt construction, injected runner behavior, default output path, request text construction, and dry-run output.

- [ ] **Step 2: Run the tests and confirm they fail**

Run:

```bash
PYTHONPATH=agent python3 -m unittest agent.tests.test_fishing_agent_cli -v
```

Expected: import failure because fishing modules do not exist yet.

- [ ] **Step 3: Implement the fishing modules**

Use the same runner and CLI pattern as `screenplay_cli.py`, but load `screenplay-master` and `ai-fishing-short-drama`.

- [ ] **Step 4: Run the fishing tests**

Run:

```bash
PYTHONPATH=agent python3 -m unittest agent.tests.test_fishing_agent_cli -v
```

Expected: all fishing tests pass.

### Task 2: Fishing Skill

**Files:**
- Create: `skills/ai-fishing-short-drama/SKILL.md`
- Create: `skills/ai-fishing-short-drama/references/world-bible.md`
- Create: `skills/ai-fishing-short-drama/references/level-library.md`
- Create: `skills/ai-fishing-short-drama/references/script-output-spec.md`
- Create: `skills/ai-fishing-short-drama/references/fishing-safety-compliance.md`
- Create: `skills/ai-fishing-short-drama/references/platform-variants.md`
- Create: `skills/ai-fishing-short-drama/assets/episode-pack-template.md`

- [ ] **Step 1: Create a concise `SKILL.md`**

Define trigger conditions for AI fishing short dramas, fishing challenge episodes, fish level libraries, fish-system rules, and fishing script packs.

- [ ] **Step 2: Split current Gofishing source docs into references**

Move world rules, level library, script output structure, safety rules, and platform versions into separate reference files.

### Task 3: Documentation And Verification

**Files:**
- Modify: `agent/README.md`

- [ ] **Step 1: Document fishing CLI usage**

Add dry-run and live command examples.

- [ ] **Step 2: Run focused and full tests**

Run:

```bash
PYTHONPATH=agent python3 -m unittest agent.tests.test_fishing_agent_cli -v
PYTHONPATH=agent python3 -m unittest discover -s agent/tests -v
```

Expected: all tests pass.
