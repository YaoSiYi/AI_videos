from __future__ import annotations

from collections.abc import Callable

from .agent import AgentDependencyError
from .audio_prompts import audio_instructions, build_audio_prompt

RunnerFunc = Callable[[str, str, str], str]


def generate_audio_pack(
    request_text: str,
    script_context: str,
    storyboard_context: str,
    consistency_context: str,
    audio_reference_context: str,
    skill_context: str,
    model: str,
    platform: str | None = None,
    duration: str | None = None,
    audio_style: str | None = None,
    runner: RunnerFunc | None = None,
) -> str:
    instructions = audio_instructions()
    prompt = build_audio_prompt(
        request_text=request_text,
        script_context=script_context,
        storyboard_context=storyboard_context,
        consistency_context=consistency_context,
        audio_reference_context=audio_reference_context,
        skill_context=skill_context,
        platform=platform,
        duration=duration,
        audio_style=audio_style,
    )
    active_runner = runner or run_openai_audio_agent
    return active_runner(prompt, instructions, model)


def run_openai_audio_agent(prompt: str, instructions: str, model: str) -> str:
    try:
        from agents import Agent, Runner
    except ModuleNotFoundError as exc:
        raise AgentDependencyError(
            "缺少 openai-agents 依赖。请先安装项目依赖。"
        ) from exc

    agent = Agent(
        name="音乐音效唱腔设计师",
        instructions=instructions,
        model=model,
    )
    result = Runner.run_sync(agent, prompt)
    return str(result.final_output).strip()
