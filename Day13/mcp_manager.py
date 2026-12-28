"""
MCP_Manager manages 2 things.
1. stores all the tool_registry information. which does the tool mapping
2. It gets the correct mapping from tool_registry go to the correct server and execute the correct tools.
"""
from mcp_client import(
    connect,
    disconnect,
    discover_tools,
    execute_tool
)

"""
This function accepts list of servers and does mapping of server and client.
"""
async def create_tool_registry(servers):
    clients = []
    # This will map the server with correcponding clients.
    tool_registry = {}

    for server in servers:
        client = await connect(server)
        clients.append(client)
        tools = await discover_tools(client)
        for tool in tools:
            tool_registry[
                tool.name
            ] = {
                "client": client,
                "tool": tool
            }
    return clients, tool_registry

async def close_servers(clients):
    for client in clients:
        await disconnect(client)

async def run_tool(
    tool_registry,
    tool_name,
    arguments
):
    entry = tool_registry.get(
        tool_name
    )

    if entry is None:
        raise ValueError(
            f"Unknown tool: {tool_name}"
        )
    return await execute_tool(
        entry["client"],
        tool_name,
        arguments
    )
