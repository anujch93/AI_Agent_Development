import sys
from pathlib import Path
from fastmcp import Client
from fastmcp.client.transports import StdioTransport

async def connect():
    """
    Connect to the MCP Server over STDIO using the active Python interpreter.
    """
    server_path = Path(__file__).resolve().parent/"server.py"
    transport = StdioTransport(
        command=sys.executable,
        args=[str(server_path)],
    )
    client = Client(transport)
    # This starts the python server and establishes communication b/w MCP protocl.
    await client.__aenter__()  
    print("Connected to MCP Server.")
    return client

async def disconnect(client):
    """
    Close the MCP connection.
    """
    await client.__aexit__(None,None,None)
    # It terminates the server process and release all resources.

async def discover_tools(client):
    """
    Retrieve all tools from the server
    """
    tools = await client.list_tools()
    return tools

async def execute_tool(client, tool_name, arguments=None):
    """Execute a tool."""
    if arguments is None:
        arguments = {}
    result = await client.call_tool(tool_name,arguments)
    return result