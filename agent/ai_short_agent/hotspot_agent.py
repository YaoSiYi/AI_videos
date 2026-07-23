from __future__ import annotations

from collections.abc import Callable

from .agent import AgentDependencyError
from .hotspot_prompts import build_hotspot_prompt, hotspot_instructions

RunnerFunc = Callable[[str, str, str], str]


def generate_hotspot_report(
    request_text: str,
    source_context: str,
    skill_context: str,
    model: str,
    report_date: str | None = None,
    platform: str | None = None,
    target_audience: str | None = None,
    content_lane: str | None = None,
    project_goal: str | None = None,
    runner: RunnerFunc | None = None,
) -> str:
    instructions = hotspot_instructions()
    prompt = build_hotspot_prompt(
        request_text=request_text,
        source_context=source_context,
        skill_context=skill_context,
        report_date=report_date,
        platform=platform,
        target_audience=target_audience,
        content_lane=content_lane,
        project_goal=project_goal,
    )
    active_runner = runner or run_openai_hotspot_agent
    return active_runner(prompt, instructions, model)


def run_openai_hotspot_agent(prompt: str, instructions: str, model: str) -> str:
    try:
        from agents import Agent, Runner
    except ModuleNotFoundError as exc:
        raise AgentDependencyError(
            "缺少 openai-agents 依赖。请先安装项目依赖。"
        ) from exc

    agent = Agent(
        name="热点选题雷达",
        instructions=instructions,
        model=model,
    )
    result = Runner.run_sync(agent, prompt)
    return str(result.final_output).strip()
