from __future__ import annotations

from collections.abc import Callable

from .agent import AgentDependencyError
from .color_style_prompts import build_color_style_prompt, color_style_instructions

RunnerFunc = Callable[[str, str, str], str]


def generate_color_style_card(
    request_text: str,
    script_context: str,
    visual_context: str,
    skill_context: str,
    model: str,
    platform: str | None = None,
    target_use: str | None = None,
    style_goal: str | None = None,
    scene: str | None = None,
    runner: RunnerFunc | None = None,
) -> str:
    instructions = color_style_instructions()
    prompt = build_color_style_prompt(
        request_text=request_text,
        script_context=script_context,
        visual_context=visual_context,
        skill_context=skill_context,
        platform=platform,
        target_use=target_use,
        style_goal=style_goal,
        scene=scene,
    )
    active_runner = runner or run_openai_color_style_agent
    return active_runner(prompt, instructions, model)


def run_openai_color_style_agent(prompt: str, instructions: str, model: str) -> str:
    try:
        from agents import Agent, Runner
    except ModuleNotFoundError as exc:
        raise AgentDependencyError(
            "缺少 openai-agents 依赖。请先安装项目依赖。"
        ) from exc

    agent = Agent(
        name="剧本专属色卡设计师",
        instructions=instructions,
        model=model,
    )
    result = Runner.run_sync(agent, prompt)
    return str(result.final_output).strip()
