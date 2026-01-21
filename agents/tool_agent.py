# This agent decides when to use tools to complete a task

from tools.search_tool import search_tool

def tool_agent(task):
    # Agent uses a tool to get information

    tool_result = search_tool(task)

    return tool_result
