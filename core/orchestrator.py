from agents.manager import choose_agent
from agents import research, coding, support, general

AGENTS = {
    "research": ("Research Agent", research.handle),
    "coding": ("Coding Agent", coding.handle),
    "support": ("Customer Support Agent", support.handle),
    "general": ("General Assistant", general.handle),
}

def route_task(task: str) -> dict:
    agent_key = choose_agent(task)
    agent_name, handler = AGENTS[agent_key]
    return {"agent_key": agent_key, "agent_name": agent_name, "response": handler(task)}
