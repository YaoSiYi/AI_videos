from __future__ import annotations

from collections.abc import Callable

from .agent import AgentDependencyError
from .orchestrator_prompts import build_orchestration_prompt, orchestration_instructions

RunnerFunc = Callable[[str, str, str], str]


def generate_orchestration_plan(
    request_text: str,
    inventory_context: str,
    skill_context: str,
    model: str,
    project_goal: str | None = None,
    platform: str | None = None,
    target_audience: str | None = None,
    scene: str | None = None,
    runner: RunnerFunc | None = None,
) -> str:
    instructions = orchestration_instructions()
    prompt = build_orchestration_prompt(
        request_text=request_text,
        inventory_context=inventory_context,
        skill_context=skill_context,
        project_goal=project_goal,
        platform=platform,
        target_audience=target_audience,
        scene=scene,
    )
    active_runner = runner or run_openai_orchestrator_agent
    return active_runner(prompt, instructions, model)


def run_openai_orchestrator_agent(prompt: str, instructions: str, model: str) -> str:
    try:
        from agents import Agent, Runner
    except ModuleNotFoundError as exc:
        raise AgentDependencyError(
            "缺少 openai-agents 依赖。请先安装项目依赖。"
        ) from exc

    agent = Agent(
        name="AI短片总控编排",
        instructions=instructions,
        model=model,
    )
    result = Runner.run_sync(agent, prompt)
    return str(result.final_output).strip()
