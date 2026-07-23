from __future__ import annotations

from collections.abc import Callable

from .agent import AgentDependencyError
from .screenplay_prompts import build_screenplay_prompt, screenplay_instructions

RunnerFunc = Callable[[str, str, str], str]


def generate_screenplay_pack(
    request_text: str,
    skill_context: str,
    model: str,
    mode: str | None = None,
    platform: str | None = None,
    deliverable: str | None = None,
    runner: RunnerFunc | None = None,
) -> str:
    instructions = screenplay_instructions()
    prompt = build_screenplay_prompt(
        request_text=request_text,
        skill_context=skill_context,
        mode=mode,
        platform=platform,
        deliverable=deliverable,
    )
    active_runner = runner or run_openai_screenplay_agent
    return active_runner(prompt, instructions, model)


def run_openai_screenplay_agent(prompt: str, instructions: str, model: str) -> str:
    try:
        from agents import Agent, Runner
    except ModuleNotFoundError as exc:
        raise AgentDependencyError(
            "缺少 openai-agents 依赖。请先安装项目依赖。"
        ) from exc

    agent = Agent(
        name="中文短剧剧本生成器",
        instructions=instructions,
        model=model,
    )
    result = Runner.run_sync(agent, prompt)
    return str(result.final_output).strip()
