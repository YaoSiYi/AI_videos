from __future__ import annotations

from collections.abc import Callable

from .agent import AgentDependencyError
from .publishing_prompts import build_publishing_prompt, publishing_instructions

RunnerFunc = Callable[[str, str, str], str]


def generate_publishing_pack(
    request_text: str,
    script_context: str,
    editing_context: str,
    retention_context: str,
    skill_context: str,
    model: str,
    platform: str | None = None,
    target_audience: str | None = None,
    publish_goal: str | None = None,
    package_style: str | None = None,
    runner: RunnerFunc | None = None,
) -> str:
    instructions = publishing_instructions()
    prompt = build_publishing_prompt(
        request_text=request_text,
        script_context=script_context,
        editing_context=editing_context,
        retention_context=retention_context,
        skill_context=skill_context,
        platform=platform,
        target_audience=target_audience,
        publish_goal=publish_goal,
        package_style=package_style,
    )
    active_runner = runner or run_openai_publishing_agent
    return active_runner(prompt, instructions, model)


def run_openai_publishing_agent(prompt: str, instructions: str, model: str) -> str:
    try:
        from agents import Agent, Runner
    except ModuleNotFoundError as exc:
        raise AgentDependencyError(
            "缺少 openai-agents 依赖。请先安装项目依赖。"
        ) from exc

    agent = Agent(
        name="发布包装心理分析师",
        instructions=instructions,
        model=model,
    )
    result = Runner.run_sync(agent, prompt)
    return str(result.final_output).strip()
