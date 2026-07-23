from __future__ import annotations

from collections.abc import Callable

from .agent import AgentDependencyError
from .retention_prompts import build_retention_prompt, retention_instructions

RunnerFunc = Callable[[str, str, str], str]


def generate_retention_report(
    request_text: str,
    script_context: str,
    skill_context: str,
    model: str,
    platform: str | None = None,
    target_audience: str | None = None,
    goal: str | None = None,
    runner: RunnerFunc | None = None,
) -> str:
    instructions = retention_instructions()
    prompt = build_retention_prompt(
        request_text=request_text,
        script_context=script_context,
        skill_context=skill_context,
        platform=platform,
        target_audience=target_audience,
        goal=goal,
    )
    active_runner = runner or run_openai_retention_agent
    return active_runner(prompt, instructions, model)


def run_openai_retention_agent(prompt: str, instructions: str, model: str) -> str:
    try:
        from agents import Agent, Runner
    except ModuleNotFoundError as exc:
        raise AgentDependencyError(
            "缺少 openai-agents 依赖。请先安装项目依赖。"
        ) from exc

    agent = Agent(
        name="观众留存策略师",
        instructions=instructions,
        model=model,
    )
    result = Runner.run_sync(agent, prompt)
    return str(result.final_output).strip()
