from agents.planner_agent import planner_agent
from agents.research_agent import research_agent
from agents.tool_agent import tool_agent
from agents.memory_agent import memory_agent
from agents.safety_agent import safety_agent

def run_multi_agent_system(goal):
    plan = planner_agent(goal)

    final_results = []

    for step in plan:

        # Safety check before execution
        if not safety_agent(step):
            final_results.append({
                "step": step,
                "error": "Blocked by safety agent"
            })
            continue

        research = research_agent(step)
        tool_output = tool_agent(step)

        memory_agent({
            "step": step,
            "research": research,
            "tool_output": tool_output
        })

        final_results.append({
            "step": step,
            "research": research,
            "tool_output": tool_output
        })

    return final_results
