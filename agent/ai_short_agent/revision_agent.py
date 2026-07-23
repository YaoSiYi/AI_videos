from __future__ import annotations

from collections.abc import Callable

from .agent import AgentDependencyError
from .revision_prompts import build_revision_prompt, revision_instructions

RunnerFunc = Callable[[str, str, str], str]


def generate_revision_pack(
    request_text: str,
    script_context: str,
    skill_context: str,
    model: str,
    retention_context: str | None = None,
    platform: str | None = None,
    revision_mode: str | None = None,
    runner: RunnerFunc | None = None,
) -> str:
    instructions = revision_instructions()
    prompt = build_revision_prompt(
        request_text=request_text,
        script_context=script_context,
        skill_context=skill_context,
        retention_context=retention_context,
        platform=platform,
        revision_mode=revision_mode,
    )
    active_runner = runner or run_openai_revision_agent
    return active_runner(prompt, instructions, model)


def run_openai_revision_agent(prompt: str, instructions: str, model: str) -> str:
    try:
        from agents import Agent, Runner
    except ModuleNotFoundError as exc:
        raise AgentDependencyError(
            "缺少 openai-agents 依赖。请先安装项目依赖。"
        ) from exc

    agent = Agent(
        name="剧本审校改稿师",
        instructions=instructions,
        model=model,
    )
    result = Runner.run_sync(agent, prompt)
    return str(result.final_output).strip()
