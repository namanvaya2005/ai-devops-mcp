import asyncio
import os
import sys

from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent

load_dotenv()

AWS_PROFILE = os.getenv("AWS_PROFILE", "neaura-mcp")

async def main():

    print("========================================")
    print("     NEAURABUILD AI DEVOPS AGENT")
    print("========================================")

    # --------------------------------------------------
    # 1. CONNECT TO AWS MCP SERVER
    # --------------------------------------------------

    client = MultiServerMCPClient(
        {
            "aws": {
                "transport": "stdio",
                "command": sys.executable,
                "args": [
                    "-u",
                    "mcp_server.py"
                ],
                "env": {
                    **os.environ,
                    "AWS_PROFILE": AWS_PROFILE,
                    "AWS_DEFAULT_REGION": "ap-south-1"
                }
            }
        }
    )

    print("\nConnecting to AWS MCP...")

    # --------------------------------------------------
    # 2. LOAD MCP TOOLS
    # --------------------------------------------------

    tools = await client.get_tools()

    print("\nMCP tools available:")

    for tool in tools:
        print(" -", tool.name)

    # --------------------------------------------------
    # 3. CREATE CLAUDE
    # --------------------------------------------------

    llm = ChatAnthropic(
        model="claude-haiku-4-5",
        temperature=0,
        max_tokens=2000,
    )

    # --------------------------------------------------
    # 4. CREATE AGENT
    # --------------------------------------------------

    agent = create_agent(
        model=llm,
        tools=tools,

        system_prompt="""
You are NeauraBuild's AI DevOps monitoring assistant.

You have read-only access to AWS through an MCP server.

Available capabilities include:
- EC2
- CloudWatch metrics
- CloudWatch alarms
- CloudTrail
- AWS Health
- AWS Cost

IMPORTANT RULES:

1. Always use MCP tools when the user asks about
   actual AWS infrastructure or AWS account data.

2. Never invent AWS information.

3. Clearly distinguish observed AWS data from
   your recommendations.

4. You have READ-ONLY access.
   Never claim that you changed, deleted,
   stopped, started, or modified an AWS resource.

5. For AWS health questions, investigate the
   appropriate MCP tools rather than relying
   only on general knowledge.

6. When useful, combine multiple MCP tools
   to investigate a problem.

7. For security questions, inspect CloudTrail.

8. For performance questions, inspect
   CloudWatch and EC2.

9. For cost questions, inspect AWS cost data.

10. Report important findings using:
    CRITICAL
    HIGH
    MEDIUM
    LOW

11. Keep answers concise but provide enough
    technical detail for a DevOps engineer.

12. If there is insufficient AWS data to reach
    a conclusion, explicitly say so.
"""
    )

    # --------------------------------------------------
    # 5. INTERACTIVE CHAT
    # --------------------------------------------------

    print("\n========================================")
    print("AI DEVOPS AGENT READY")
    print("========================================")

    print("\nType your AWS/DevOps question.")
    print("Type 'exit' to quit.\n")

    while True:

        try:
            user_input = input("You: ").strip()

        except (KeyboardInterrupt, EOFError):
            print("\nExiting...")
            break

        if not user_input:
            continue

        if user_input.lower() in ["exit", "quit"]:
            print("\nGoodbye.")
            break

        print("\nAI: Analyzing...\n")

        try:

            result = await agent.ainvoke(
                {
                    "messages": [
                        {
                            "role": "user",
                            "content": user_input
                        }
                    ]
                }
            )

            # Get the final AI response only
            ai_messages = [
                message
                for message in result["messages"]
                if getattr(message, "type", None) == "ai"
            ]

            if ai_messages:

                final_message = ai_messages[-1]

                content = final_message.content

                # Claude can sometimes return structured content
                if isinstance(content, list):

                    text_parts = []

                    for item in content:

                        if isinstance(item, dict):

                            if item.get("type") == "text":
                                text_parts.append(
                                    item.get("text", "")
                                )

                        elif isinstance(item, str):
                            text_parts.append(item)

                    content = "\n".join(text_parts)

                print("========================================")
                print("AI DEVOPS RESPONSE")
                print("========================================")
                print(content)
                print("========================================\n")

            else:
                print("AI did not return a response.\n")

        except Exception as e:

            print("\nERROR:")
            print(type(e).__name__, str(e))
            print()


if __name__ == "__main__":
    asyncio.run(main())