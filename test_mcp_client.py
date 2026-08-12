import asyncio
import sys
import os

from langchain_mcp_adapters.client import MultiServerMCPClient


async def main():

    print("Python:", sys.executable)

    client = MultiServerMCPClient(
        {
            "test": {
                "transport": "stdio",
                "command": sys.executable,
                "args": ["-u", "test_mcp_server.py"],
                "env": {
                    **os.environ
                }
            }
        }
    )

    print("Connecting...")

    tools = await client.get_tools()

    print("\nTOOLS FOUND:")

    for tool in tools:
        print("-", tool.name)

    print("\nSuccess!")


if __name__ == "__main__":
    asyncio.run(main())