from __future__ import annotations

from collections.abc import Callable

from .agent import AgentDependencyError
from .editing_prompts import build_editing_prompt, editing_instructions

RunnerFunc = Callable[[str, str, str], str]


def generate_editing_pack(
    request_text: str,
    script_context: str,
    storyboard_context: str,
    audio_context: str,
    retention_context: str,
    skill_context: str,
    model: str,
    platform: str | None = None,
    duration: str | None = None,
    pace_style: str | None = None,
    runner: RunnerFunc | None = None,
) -> str:
    instructions = editing_instructions()
    prompt = build_editing_prompt(
        request_text=request_text,
        script_context=script_context,
        storyboard_context=storyboard_context,
        audio_context=audio_context,
        retention_context=retention_context,
        skill_context=skill_context,
        platform=platform,
        duration=duration,
        pace_style=pace_style,
    )
    active_runner = runner or run_openai_editing_agent
    return active_runner(prompt, instructions, model)


def run_openai_editing_agent(prompt: str, instructions: str, model: str) -> str:
    try:
        from agents import Agent, Runner
    except ModuleNotFoundError as exc:
        raise AgentDependencyError(
            "缺少 openai-agents 依赖。请先安装项目依赖。"
        ) from exc

    agent = Agent(
        name="剪辑节奏设计师",
        instructions=instructions,
        model=model,
    )
    result = Runner.run_sync(agent, prompt)
    return str(result.final_output).strip()
