from __future__ import annotations

from collections.abc import Callable

from .agent import AgentDependencyError
from .consistency_prompts import build_consistency_prompt, consistency_instructions

RunnerFunc = Callable[[str, str, str], str]


def generate_consistency_pack(
    request_text: str,
    script_context: str,
    storyboard_context: str,
    character_context: str,
    scene_context: str,
    skill_context: str,
    model: str,
    target_tool: str | None = None,
    aspect_ratio: str | None = None,
    runner: RunnerFunc | None = None,
) -> str:
    instructions = consistency_instructions()
    prompt = build_consistency_prompt(
        request_text=request_text,
        script_context=script_context,
        storyboard_context=storyboard_context,
        character_context=character_context,
        scene_context=scene_context,
        skill_context=skill_context,
        target_tool=target_tool,
        aspect_ratio=aspect_ratio,
    )
    active_runner = runner or run_openai_consistency_agent
    return active_runner(prompt, instructions, model)


def run_openai_consistency_agent(prompt: str, instructions: str, model: str) -> str:
    try:
        from agents import Agent, Runner
    except ModuleNotFoundError as exc:
        raise AgentDependencyError(
            "缺少 openai-agents 依赖。请先安装项目依赖。"
        ) from exc

    agent = Agent(
        name="角色场景一致性师",
        instructions=instructions,
        model=model,
    )
    result = Runner.run_sync(agent, prompt)
    return str(result.final_output).strip()
