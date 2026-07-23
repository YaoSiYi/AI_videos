from __future__ import annotations

from collections.abc import Callable

from .agent import AgentDependencyError
from .storyboard_prompts import build_storyboard_prompt, storyboard_instructions

RunnerFunc = Callable[[str, str, str], str]


def generate_storyboard_pack(
    request_text: str,
    script_context: str,
    director_context: str,
    skill_context: str,
    model: str,
    target_tool: str | None = None,
    aspect_ratio: str | None = None,
    visual_style: str | None = None,
    runner: RunnerFunc | None = None,
) -> str:
    instructions = storyboard_instructions()
    prompt = build_storyboard_prompt(
        request_text=request_text,
        script_context=script_context,
        director_context=director_context,
        skill_context=skill_context,
        target_tool=target_tool,
        aspect_ratio=aspect_ratio,
        visual_style=visual_style,
    )
    active_runner = runner or run_openai_storyboard_agent
    return active_runner(prompt, instructions, model)


def run_openai_storyboard_agent(prompt: str, instructions: str, model: str) -> str:
    try:
        from agents import Agent, Runner
    except ModuleNotFoundError as exc:
        raise AgentDependencyError(
            "缺少 openai-agents 依赖。请先安装项目依赖。"
        ) from exc

    agent = Agent(
        name="分镜视觉提示词师",
        instructions=instructions,
        model=model,
    )
    result = Runner.run_sync(agent, prompt)
    return str(result.final_output).strip()
