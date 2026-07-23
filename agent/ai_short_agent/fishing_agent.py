from __future__ import annotations

from collections.abc import Callable

from .agent import AgentDependencyError
from .fishing_prompts import build_fishing_prompt, fishing_instructions

RunnerFunc = Callable[[str, str, str], str]


def generate_fishing_episode_pack(
    request_text: str,
    skill_context: str,
    model: str,
    duration: str | None = None,
    platform: str | None = None,
    tone: str | None = None,
    runner: RunnerFunc | None = None,
) -> str:
    instructions = fishing_instructions()
    prompt = build_fishing_prompt(
        request_text=request_text,
        skill_context=skill_context,
        duration=duration,
        platform=platform,
        tone=tone,
    )
    active_runner = runner or run_openai_fishing_agent
    return active_runner(prompt, instructions, model)


def run_openai_fishing_agent(prompt: str, instructions: str, model: str) -> str:
    try:
        from agents import Agent, Runner
    except ModuleNotFoundError as exc:
        raise AgentDependencyError(
            "缺少 openai-agents 依赖。请先安装项目依赖。"
        ) from exc

    agent = Agent(
        name="AI钓鱼闯关短剧生成器",
        instructions=instructions,
        model=model,
    )
    result = Runner.run_sync(agent, prompt)
    return str(result.final_output).strip()
