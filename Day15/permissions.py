"""
Which agent access what tools.
- agent: agent name
- set(): set of tools
"""
TOOL_PERMISSIONS = {
    "research": {
        "get_weather",
        "read_file"
    },
    "coding": {
        "read_file"
    },
    "review": {
        "read_file"
    },
    "manager": {
        "get_weather",
        "read_file"
    }
}

"""
This function takes 2 arguments.
- agent_name: agent having permission of tool
- tool_name: tool
"""
def is_tool_allowed(
        agent_name,
        tool_name
):
    allowed_tools = (
        TOOL_PERMISSIONS.get(
            agent_name,
            set()
        )
    )
    return (tool_name in allowed_tools)

"""
Test method to check permission given to agents.
"""
def demonstrate_permissions():
    examples = [
        ("research", "read_file"),
        ("coding", "get_weather"),
        ("review", "read_file"),
        ("manager", "get_weather")
    ]
    print("\nPermission Demonstration")
    print("-"*30)

    for agent_name, tool_name in examples:
        allowed = is_tool_allowed(
            agent_name,
            tool_name
        )
        print(
            f"{agent_name:10} -> "
            f"{tool_name:12} :"
            f"{"Allowed" if allowed else "Denied"}"
        )