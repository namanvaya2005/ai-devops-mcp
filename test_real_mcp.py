import asyncio
import os
import sys

from langchain_mcp_adapters.client import MultiServerMCPClient


async def main():

    print("Python:", sys.executable)
    print("Starting real AWS MCP server...")

    client = MultiServerMCPClient(
        {
            "aws": {
                "transport": "stdio",
                "command": sys.executable,
                "args": ["-u", "mcp_server.py"],
                "env": {
                    **os.environ,
                    "AWS_PROFILE": "neaura-mcp",
                    "AWS_DEFAULT_REGION": "ap-south-1"
                }
            }
        }
    )

    print("Connecting...")

    tools = await client.get_tools()

    print("\nTOOLS FOUND:")

    for tool in tools:
        print("-", tool.name)

    print("\nSUCCESS!")


if __name__ == "__main__":
    asyncio.run(main())