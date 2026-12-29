"""
Test fetching and executing the tools from the mcp server
"""
import asyncio
from fastmcp import Client

async def main():
    client = Client(
        "weather_mcp_server/server.py"
    )
    await client.__aenter__()
    try:
        resources = await client.list_resources()

        print("\nAvailable Resources")
        print("----------------")

        for resource in resources:
            print(resource.uri)
        
        result = await client.read_resource(
            "weather://cities"
        )

        print("\nResource Content")
        print("-------------")
        print(result)

    finally:
        await client.__aexit__(None, None, None)

if __name__ == "__main__":
    asyncio.run(main())
