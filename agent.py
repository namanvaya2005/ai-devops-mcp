import asyncio

from langchain_aws import ChatBedrockConverse
from langchain_mcp_adapters.client import MultiServerMCPClient


AWS_PROFILE = "neaura-mcp"
AWS_REGION = "us-east-1"


async def main():

    # -------------------------------------------------
    # 1. Connect LangChain to our MCP server
    # -------------------------------------------------

    client = MultiServerMCPClient(
        {
            "aws_mcp": {
                "transport": "stdio",
                "command": "python",
                "args": ["mcp_server.py"],
                "env": {
                    "AWS_PROFILE": AWS_PROFILE,
                    "AWS_DEFAULT_REGION": "ap-south-1"
                }
            }
        }
    )

    # -------------------------------------------------
    # 2. Load MCP tools
    # -------------------------------------------------

    tools = await client.get_tools()

    print("\n================================")
    print("MCP TOOLS DISCOVERED")
    print("================================")

    for tool in tools:
        print("-", tool.name)

    # -------------------------------------------------
    # 3. Create Bedrock LLM
    # -------------------------------------------------

    llm = ChatBedrockConverse(
        model="amazon.nova-lite-v1:0",
        region_name=AWS_REGION,
        credentials_profile_name=AWS_PROFILE,
        max_tokens=1000,
        temperature=0.2
    )

    # -------------------------------------------------
    # 4. Ask the LLM about the available AWS tools
    # -------------------------------------------------

    response = await llm.ainvoke(
        """
        You are an AWS DevOps assistant.

        You have access to an MCP server containing
        AWS infrastructure tools.

        Explain which AWS tools are available to you.
        Do not execute any tools yet.
        """
    )

    print("\n================================")
    print("LLM RESPONSE")
    print("================================")
    print(response.content)


if __name__ == "__main__":
    asyncio.run(main())