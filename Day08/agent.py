import asyncio
from openai import OpenAI
from dotenv import load_dotenv
import os
from mcp_client import(
    connect,
    disconnect,
    discover_tools,
    execute_tool
)

# Load configuration
load_dotenv()

# Create AI client 
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

async def main():
    # Step 1: Connect to the MCP server.
    mcp_client = await connect()
    # Step 2: Discover all available tools.
    tools = await discover_tools(mcp_client)
    print("Available Tools:")
    for tool in tools:
        print(tool.name)

   # Step 3: let ollama choose the best tool.
    user_request = input("\nUser:")
    tool_name = planner(user_request,tools)
    print("Planner Selected:", tool_name)
    # Step 5: Execute following tool.
    tool_result = await execute_tool(mcp_client, tool_name)
    # Step 6: Generate a natural response.
    final_answer = generate_response(user_request,tool_result)
    print(final_answer)
    # Disconect the mcp server after getting tools.
    await disconnect(mcp_client)

# Convert tool and its description into text.
def build_tool_descriptions(tools):
    descriptions = ""
    for tool in tools:
        descriptions += f"""
        Tool: 
        {tool.name}
        Description: 
        {tool.description}
        ---------------------
        """
    return descriptions

def planner(user_request, tools):
    tools_descriptions = build_tool_descriptions(tools)
    prompt = f"""
    You are an AI Planner.
    Available Tools
    {tools_descriptions}
    Instructions
    1. Select the best tool.
    2. Reply only with the tool name.
    3. Do not explain.
    
    User Request:
    {user_request}
    """
    
    # Give this prompt to LLM model.
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    # Step 4: Ollama returns the best tool name.
    tool_name = response.choices[0].message.content
    return tool_name.strip()

def generate_response(user_request, tool_result):
    prompt = f"""
    The user asked: {user_request}
    The tool returned: {tool_result}

    Respond directly to the user in a natural, conversational way.

    Use the tool result as the factual source.
    Keep the response concise.
    """
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    asyncio.run(main())
