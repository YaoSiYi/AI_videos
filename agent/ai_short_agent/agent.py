from __future__ import annotations

from collections.abc import Callable

from .prompts import build_director_prompt, director_instructions

RunnerFunc = Callable[[str, str, str], str]


class AgentDependencyError(RuntimeError):
    """Raised when live agent dependencies are not installed."""


def generate_director_pack(
    scene_number: str,
    scene_markdown: str,
    skill_context: str,
    model: str,
    runner: RunnerFunc | None = None,
) -> str:
    instructions = director_instructions()
    prompt = build_director_prompt(scene_number, scene_markdown, skill_context)
    active_runner = runner or run_openai_agent
    return active_runner(prompt, instructions, model)


def run_openai_agent(prompt: str, instructions: str, model: str) -> str:
    try:
        from agents import Agent, Runner
    except ModuleNotFoundError as exc:
        raise AgentDependencyError(
            "缺少 openai-agents 依赖。请先安装项目依赖。"
        ) from exc

    agent = Agent(
        name="AI短片导演",
        instructions=instructions,
        model=model,
    )
    result = Runner.run_sync(agent, prompt)
    return str(result.final_output).strip()
