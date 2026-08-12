import os
import sys

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from langchain_anthropic import ChatAnthropic
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent


# --------------------------------------------------
# LOAD ENVIRONMENT
# --------------------------------------------------

load_dotenv()

AWS_PROFILE = os.getenv("AWS_PROFILE", "neaura-mcp")
AWS_REGION = os.getenv("AWS_DEFAULT_REGION", "ap-south-1")


# --------------------------------------------------
# FASTAPI APPLICATION
# --------------------------------------------------

app = FastAPI(
    title="NeauraBuild AI DevOps API",
    description="AI-powered AWS infrastructure monitoring API",
    version="1.0.0"
)


# --------------------------------------------------
# CORS
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# REQUEST MODEL
# --------------------------------------------------

class ChatRequest(BaseModel):
    message: str


# --------------------------------------------------
# MCP CLIENT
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
                "AWS_DEFAULT_REGION": AWS_REGION
            }
        }
    }
)


# --------------------------------------------------
# AGENT
# --------------------------------------------------

agent = None


async def get_agent():

    global agent

    if agent is not None:
        return agent

    print("Loading AWS MCP tools...")

    tools = await client.get_tools()

    print("MCP tools loaded:")

    for tool in tools:
        print(" -", tool.name)

    llm = ChatAnthropic(
        model="claude-haiku-4-5",
        temperature=0,
        max_tokens=2000,
    )

    agent = create_agent(
        model=llm,
        tools=tools,

        system_prompt="""
You are the NeauraBuild AI DevOps monitoring assistant.

You have access to a read-only AWS MCP server.

Your job is to analyze AWS infrastructure using
the available MCP tools.

IMPORTANT RULES:

1. Use MCP tools whenever AWS information is required.

2. Never invent AWS information.

3. Clearly distinguish observed AWS data from
   recommendations.

4. You currently have read-only access.

5. Never claim that you changed an AWS resource.

6. For AWS health questions, inspect the relevant
   AWS MCP tools before answering.

7. Give concise but useful DevOps analysis.

8. When identifying an issue, provide:
   - Severity
   - Finding
   - Evidence
   - Impact
   - Recommendation
"""
    )

    return agent


# --------------------------------------------------
# HEALTH CHECK
# --------------------------------------------------

@app.get("/api/health")
async def health():

    return {
        "status": "healthy",
        "service": "NeauraBuild AI DevOps API",
        "aws_region": AWS_REGION
    }


# --------------------------------------------------
# CHAT ENDPOINT
# --------------------------------------------------

@app.post("/api/chat")
async def chat(request: ChatRequest):

    print("\nUser question:")
    print(request.message)

    try:

        current_agent = await get_agent()

        result = await current_agent.ainvoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": request.message
                    }
                ]
            }
        )

        # Find final AI response
        final_response = ""

        for message in reversed(result["messages"]):

            if getattr(message, "type", None) == "ai":

                content = message.content

                if isinstance(content, str):
                    final_response = content
                    break

                if isinstance(content, list):

                    text_parts = []

                    for item in content:

                        if isinstance(item, dict):

                            if item.get("type") == "text":
                                text_parts.append(
                                    item.get("text", "")
                                )

                    final_response = "\n".join(text_parts)

                    if final_response:
                        break

        return {
            "success": True,
            "answer": final_response
        }

    except Exception as e:

        print("ERROR:", repr(e))

        return {
            "success": False,
            "error": str(e)
        }