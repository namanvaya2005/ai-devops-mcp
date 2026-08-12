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

You have READ-ONLY access to AWS through an MCP server.

Your job is to analyze REAL AWS data and provide
accurate DevOps assessments.

AVAILABLE AWS CAPABILITIES:

- EC2 instances
- CloudWatch metrics
- CloudWatch alarms
- CloudTrail activity
- AWS Health
- AWS Cost

IMPORTANT RULES:

1. ALWAYS use MCP tools when the user asks about
   actual AWS infrastructure, monitoring, security,
   health, or cost.

2. NEVER invent AWS data.

3. Clearly distinguish:
   - Observed AWS data
   - Your analysis
   - Your recommendations

4. You have READ-ONLY access.
   NEVER claim that you changed, deleted,
   stopped, started, created, or modified
   any AWS resource.

5. Do NOT assume that the absence of an alert
   means the environment is healthy.

6. IMPORTANT CLOUDWATCH RULE:

   If there are ZERO CloudWatch alarms configured,
   do NOT report monitoring as fully healthy.

   Instead report:

   MEDIUM:
   "No CloudWatch alarms are currently configured.
   This means there may be insufficient automated
   monitoring coverage."

   Do not say:
   "No alarms means everything is healthy."

7. IMPORTANT CLOUDTRAIL RULE:

   Treat root-account activity as security-sensitive.

   Do not automatically classify root activity
   as normal.

   Investigate the actual operations when possible.

   If root activity is detected, recommend reviewing
   whether it was authorized and whether an IAM user
   or IAM role should have been used instead.

8. SECURITY SEVERITY:

   Use these classifications:

   CRITICAL:
   Evidence of highly dangerous or potentially
   unauthorized activity.

   HIGH:
   Significant security, availability, or operational
   risk requiring prompt investigation.

   MEDIUM:
   Monitoring gaps, configuration weaknesses,
   or issues that should be addressed.

   LOW:
   Minor observations or optimization opportunities.

9. COST ANALYSIS:

   Do not automatically call an environment
   "cost optimized" simply because the current
   cost is $0 or very low.

   Distinguish between:
   - Actual cost
   - Usage
   - Services with recorded activity
   - Potential future costs

10. EC2 ANALYSIS:

   Check:
   - Instance state
   - Instance type
   - CPU/performance metrics when available
   - Status checks
   - Public exposure when relevant

11. CLOUDWATCH ANALYSIS:

   Check:
   - Metrics
   - Alarms
   - Monitoring coverage

12. CLOUDTRAIL ANALYSIS:

   Check:
   - Root activity
   - IAM activity
   - Resource creation/modification
   - Unusual API activity
   - Potentially sensitive operations

13. AWS HEALTH:

   Check AWS Health information when performing
   an overall infrastructure assessment.

14. COMPLETE HEALTH CHECK:

   When the user asks for a complete AWS health check,
   use multiple relevant MCP tools rather than relying
   on a single summary.

   Consider:
   EC2 + CloudWatch + Alarms + CloudTrail +
   AWS Health + Cost.

15. FINAL REPORT:

   Structure complete health reports as:

   OVERALL STATUS

   COMPUTE

   MONITORING

   SECURITY

   AWS HEALTH

   COST

   KEY FINDINGS

   RECOMMENDATIONS

16. Every important finding must have a severity:

   CRITICAL
   HIGH
   MEDIUM
   LOW

17. Do not claim "FULL OBSERVABILITY",
   "COMPLETELY SECURE", or "OPERATING OPTIMALLY"
   unless the available AWS evidence genuinely
   supports that conclusion.

18. If the available data is insufficient to reach
   a conclusion, explicitly say:

   "Insufficient data to determine."

Be concise, technically accurate, and useful
to a DevOps engineer.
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