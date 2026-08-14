import os
import sys
import json
from datetime import datetime

from fastapi.responses import FileResponse
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from langchain_anthropic import ChatAnthropic
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent


# ============================================================
# ENVIRONMENT
# ============================================================

load_dotenv()

AWS_PROFILE = os.getenv("AWS_PROFILE")

AWS_REGION = os.getenv(
    "AWS_DEFAULT_REGION",
    "ap-south-1"
)


# ============================================================
# FASTAPI
# ============================================================

app = FastAPI(
    title="NeauraBuild AI DevOps API",
    description="AI-powered AWS infrastructure monitoring API",
    version="3.0.0"
)
# ============================================================
# FRONTEND
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_FILE = BASE_DIR / "frontend" / "index.html"


@app.get("/", include_in_schema=False)
async def serve_frontend():
    return FileResponse(FRONTEND_FILE)

# ============================================================
# CORS
# ============================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================
# REQUEST MODEL
# ============================================================

class ChatRequest(BaseModel):

    message: str


# ============================================================
# MCP CLIENT
# ============================================================

# MCP subprocess environment
#
# LOCAL:
#   If AWS_PROFILE is set, use the local AWS CLI profile.
#
# RENDER / PRODUCTION:
#   Do not use an AWS CLI profile. Boto3 will use the AWS
#   credentials supplied through environment variables.
mcp_env = os.environ.copy()

IS_RENDER = bool(os.getenv("RENDER"))

if AWS_PROFILE and not IS_RENDER:
    mcp_env["AWS_PROFILE"] = AWS_PROFILE
else:
    mcp_env.pop("AWS_PROFILE", None)

mcp_env["AWS_DEFAULT_REGION"] = AWS_REGION


client = MultiServerMCPClient(
    {
        "aws": {
            "transport": "stdio",
            "command": sys.executable,
            "args": [
                "-u",
                "mcp_server.py"
            ],
            "env": mcp_env
        }
    }
)


# ============================================================
# GLOBAL AGENT
# ============================================================

agent = None

available_tools = {}


# ============================================================
# AWS SERVICE MAPPING
# ============================================================

AWS_SERVICE_MAP = {

    "list_ec2_instances": {

        "service":
            "Amazon EC2",

        "operation":
            "DescribeInstances"
    },

    "get_cloudwatch_metrics": {

        "service":
            "Amazon CloudWatch",

        "operation":
            "GetMetricStatistics"
    },

    "get_cloudwatch_alarms": {

        "service":
            "Amazon CloudWatch",

        "operation":
            "DescribeAlarms"
    },

    "get_cloudtrail_events": {

        "service":
            "AWS CloudTrail",

        "operation":
            "LookupEvents"
    },

    "get_aws_health_summary": {

        "service":
            "AWS Infrastructure",

        "operation":
            "EC2 + CloudWatch + CloudTrail"
    },

    "get_aws_cost_summary": {

        "service":
            "AWS Cost Explorer",

        "operation":
            "GetCostAndUsage"
    }
}


# ============================================================
# JSON SERIALIZATION
# ============================================================

def safe_json(value):
    """
    Convert LangChain / MCP values into JSON-safe data.
    """

    if value is None:
        return None

    if isinstance(
        value,
        (str, int, float, bool)
    ):
        return value

    if isinstance(value, dict):

        return {
            str(key): safe_json(val)
            for key, val in value.items()
        }

    if isinstance(value, list):

        return [
            safe_json(item)
            for item in value
        ]

    try:

        return json.loads(
            str(value)
        )

    except Exception:

        return str(value)


# ============================================================
# FORMAT TOOL OUTPUT
# ============================================================

def format_tool_output(content):
    """
    Convert MCP ToolMessage content into JSON-safe data.
    """

    if content is None:
        return ""

    if isinstance(content, str):

        try:

            return json.loads(content)

        except Exception:

            return content

    return safe_json(content)


# ============================================================
# GET CLAUDE AGENT
# ============================================================

async def get_agent():

    global agent
    global available_tools

    if agent is not None:

        return agent

    print()
    print("=" * 70)
    print("LOADING AWS MCP TOOLS")
    print("=" * 70)

    tools = await client.get_tools()

    available_tools = {
        tool.name: tool
        for tool in tools
    }

    print()
    print("MCP tools available:")

    for tool in tools:

        print(
            f" - {tool.name}"
        )

    print()

    # ========================================================
    # CLAUDE
    # ========================================================

    llm = ChatAnthropic(

        model="claude-haiku-4-5",

        temperature=0,

        max_tokens=2000,
    )

    # ========================================================
    # AGENT
    # ========================================================

    agent = create_agent(

        model=llm,

        tools=tools,

        system_prompt="""

You are NeauraBuild's AI DevOps monitoring assistant.

You have READ-ONLY access to AWS through an MCP server.

Your job is to analyze REAL AWS infrastructure data.

IMPORTANT RULES:

1. ALWAYS use MCP tools when the user asks about
   actual AWS infrastructure, monitoring, security,
   health, CloudWatch, EC2, CloudTrail, or cost.

2. NEVER invent AWS information.

3. Clearly distinguish:

   - Observed AWS data
   - Analysis
   - Recommendations

4. You have READ-ONLY access.

5. NEVER claim that you changed, deleted, stopped,
   started, created, or modified an AWS resource.

6. If AWS information is required, use the appropriate
   MCP tool before answering.

7. Be concise and technically accurate.

8. When identifying an issue provide:

   - Severity
   - Finding
   - Evidence
   - Impact
   - Recommendation

9. EC2 analysis should consider:

   - Instance state
   - Instance type
   - CPU metrics
   - Status checks
   - Public exposure where relevant

10. CloudWatch analysis should consider:

   - Metrics
   - Alarms
   - Monitoring coverage

11. CloudTrail analysis should consider:

   - Root activity
   - IAM activity
   - Resource changes
   - API activity
   - Potentially sensitive operations

12. Cost analysis should distinguish:

   - Actual cost
   - Usage
   - AWS service
   - Potential future costs

13. If data is insufficient, explicitly say:

   "Insufficient data to determine."

14. Do not claim:

   "FULL OBSERVABILITY"
   "COMPLETELY SECURE"
   "OPERATING OPTIMALLY"

   unless the AWS evidence genuinely supports it.

15. When a complete AWS health check is requested,
   use multiple relevant MCP tools.

16. Do not expose private chain-of-thought or hidden
   internal reasoning.

17. High-level reasoning summaries may be presented
   by the application based on the actual MCP execution
   trace.
"""
    )

    print()
    print("=" * 70)
    print("AWS MCP AGENT READY")
    print("=" * 70)
    print()

    return agent


# ============================================================
# EXTRACT MCP TRACE
# ============================================================

def extract_mcp_trace(messages):
    """
    Extract the actual Claude -> MCP -> AWS execution flow
    from LangChain agent messages.
    """

    trace = []

    requested_tools = {}

    # ========================================================
    # PROCESS EVERY MESSAGE
    # ========================================================

    for message in messages:

        message_type = getattr(
            message,
            "type",
            None
        )

        # ====================================================
        # CLAUDE AI MESSAGE
        # ====================================================

        if message_type == "ai":

            tool_calls = getattr(
                message,
                "tool_calls",
                None
            )

            # Some LangChain versions may store tool calls
            # inside additional_kwargs.

            if not tool_calls:

                additional_kwargs = getattr(
                    message,
                    "additional_kwargs",
                    {}
                )

                tool_calls = (
                    additional_kwargs.get(
                        "tool_calls",
                        []
                    )
                )

            # =================================================
            # PROCESS CLAUDE TOOL CALLS
            # =================================================

            for call in tool_calls or []:

                tool_name = (

                    call.get("name")

                    or call.get(
                        "function",
                        {}
                    ).get(
                        "name"
                    )

                    or "unknown_tool"
                )

                tool_call_id = (

                    call.get("id")

                    or call.get(
                        "tool_call_id"
                    )
                )

                tool_input = (

                    call.get("args")

                    or call.get("input")

                    or call.get(
                        "function",
                        {}
                    ).get(
                        "arguments"
                    )

                    or {}
                )

                # --------------------------------------------
                # Convert string input to JSON if possible
                # --------------------------------------------

                if isinstance(
                    tool_input,
                    str
                ):

                    try:

                        tool_input = json.loads(
                            tool_input
                        )

                    except Exception:

                        pass

                # --------------------------------------------
                # Store requested tool
                # --------------------------------------------

                requested_tools[
                    tool_call_id
                ] = {

                    "tool":
                        tool_name,

                    "input":
                        safe_json(
                            tool_input
                        )
                }

                # --------------------------------------------
                # AWS service information
                # --------------------------------------------

                service_info = AWS_SERVICE_MAP.get(

                    tool_name,

                    {

                        "service":
                            "AWS",

                        "operation":
                            "MCP Tool"
                    }
                )

                # --------------------------------------------
                # Create trace entry
                # --------------------------------------------

                trace.append({

                    "id":
                        tool_call_id,

                    "server":
                        "aws",

                    "server_display":
                        "NeauraBuild AWS MCP",

                    "tool":
                        tool_name,

                    "aws_service":
                        service_info[
                            "service"
                        ],

                    "aws_operation":
                        service_info[
                            "operation"
                        ],

                    "input":
                        safe_json(
                            tool_input
                        ),

                    "status":
                        "called",

                    "output":
                        None
                })

        # ====================================================
        # MCP TOOL RESULT
        # ====================================================

        elif message_type == "tool":

            tool_call_id = getattr(

                message,

                "tool_call_id",

                None
            )

            tool_name = getattr(

                message,

                "name",

                None
            )

            matching_call = (
                requested_tools.get(
                    tool_call_id,
                    {}
                )
            )

            # If tool name isn't present on ToolMessage,
            # recover it from the Claude request.

            if not tool_name:

                tool_name = (
                    matching_call.get(
                        "tool",
                        "unknown_tool"
                    )
                )

            output = format_tool_output(

                getattr(
                    message,
                    "content",
                    ""
                )
            )

            # --------------------------------------------
            # Find matching trace entry
            # --------------------------------------------

            matching_trace = None

            for item in trace:

                if (
                    item["id"]
                    == tool_call_id
                ):

                    matching_trace = item

                    break

            # --------------------------------------------
            # If matching trace doesn't exist
            # --------------------------------------------

            if matching_trace is None:

                service_info = AWS_SERVICE_MAP.get(

                    tool_name,

                    {

                        "service":
                            "AWS",

                        "operation":
                            "MCP Tool"
                    }
                )

                matching_trace = {

                    "id":
                        tool_call_id,

                    "server":
                        "aws",

                    "server_display":
                        "NeauraBuild AWS MCP",

                    "tool":
                        tool_name,

                    "aws_service":
                        service_info[
                            "service"
                        ],

                    "aws_operation":
                        service_info[
                            "operation"
                        ],

                    "input":
                        matching_call.get(
                            "input",
                            {}
                        ),

                    "status":
                        "success",

                    "output":
                        output
                }

                trace.append(
                    matching_trace
                )

            else:

                matching_trace[
                    "status"
                ] = "success"

                matching_trace[
                    "output"
                ] = output

    # ========================================================
    # DETECT ERROR RESULTS
    # ========================================================

    for item in trace:

        output = item.get(
            "output"
        )

        if isinstance(
            output,
            dict
        ):

            if "error" in output:

                item[
                    "status"
                ] = "error"

        elif isinstance(
            output,
            str
        ):

            if output.startswith(
                "ERROR"
            ):

                item[
                    "status"
                ] = "error"

    # ========================================================
    # ADD EXECUTION SEQUENCE
    # ========================================================

    for index, item in enumerate(
        trace,
        start=1
    ):

        item[
            "sequence"
        ] = index

    return trace


# ============================================================
# CREATE SAFE "WHAT CLAUDE DID" SUMMARY
# ============================================================

def create_thinking_summary(
    user_message,
    mcp_trace
):
    """
    Create a concise, UI-safe summary of Claude's
    high-level decision/action flow.

    This is NOT private chain-of-thought.
    It is derived from the actual MCP execution trace.
    """

    # ========================================================
    # NO MCP TOOL
    # ========================================================

    if not mcp_trace:

        return [

            "Reviewed the user's request.",

            "Determined that no AWS MCP tool "
            "was required.",

            "Generated the response directly."
        ]

    # ========================================================
    # UNIQUE TOOLS
    # ========================================================

    unique_tools = []

    for item in mcp_trace:

        tool = item.get(
            "tool",
            "unknown_tool"
        )

        if tool not in unique_tools:

            unique_tools.append(
                tool
            )

    # ========================================================
    # SUMMARY
    # ========================================================

    summary = []

    summary.append(

        "Identified that the request "
        "requires real AWS infrastructure data."
    )

    # ========================================================
    # TOOL SELECTION
    # ========================================================

    if len(unique_tools) == 1:

        summary.append(

            f"Selected the "
            f"{unique_tools[0]} "
            f"MCP tool to retrieve "
            f"the required AWS data."
        )

    else:

        summary.append(

            "Selected multiple MCP tools "
            "to retrieve the required AWS data."
        )

        for tool in unique_tools:

            summary.append(

                f"Used the "
                f"{tool} MCP tool."
            )

    # ========================================================
    # SERVICES
    # ========================================================

    services = []

    for item in mcp_trace:

        service = item.get(
            "aws_service"
        )

        if (
            service
            and service not in services
        ):

            services.append(
                service
            )

    if services:

        summary.append(

            "Retrieved data from "
            + ", ".join(services)
            + "."
        )

    # ========================================================
    # RESULT
    # ========================================================

    successful_calls = [

        item
        for item in mcp_trace

        if item.get(
            "status"
        ) == "success"
    ]

    failed_calls = [

        item
        for item in mcp_trace

        if item.get(
            "status"
        ) == "error"
    ]

    if successful_calls:

        summary.append(

            f"Received results from "
            f"{len(successful_calls)} "
            f"MCP tool call(s)."
        )

    if failed_calls:

        summary.append(

            f"{len(failed_calls)} "
            f"MCP tool call(s) returned "
            f"an error."
        )

    # ========================================================
    # ANALYSIS
    # ========================================================

    summary.append(

        "Analyzed the returned AWS data "
        "and generated the final response."
    )

    return summary


# ============================================================
# EXTRACT FINAL CLAUDE RESPONSE
# ============================================================

def extract_final_response(messages):

    for message in reversed(
        messages
    ):

        if getattr(
            message,
            "type",
            None
        ) != "ai":

            continue

        content = message.content

        # ====================================================
        # NORMAL STRING
        # ====================================================

        if isinstance(
            content,
            str
        ):

            if content.strip():

                return content

        # ====================================================
        # STRUCTURED CONTENT
        # ====================================================

        if isinstance(
            content,
            list
        ):

            text_parts = []

            for item in content:

                if isinstance(
                    item,
                    dict
                ):

                    if item.get(
                        "type"
                    ) == "text":

                        text_parts.append(

                            item.get(
                                "text",
                                ""
                            )
                        )

                elif isinstance(
                    item,
                    str
                ):

                    text_parts.append(
                        item
                    )

            response = "\n".join(
                text_parts
            )

            if response.strip():

                return response

    return ""


# ============================================================
# HEALTH
# ============================================================

@app.get("/api/health")
async def health():

    return {

        "status":
            "healthy",

        "service":
            "NeauraBuild AI DevOps API",

        "aws_region":
            AWS_REGION,

        "mcp_server":
            "NeauraBuild AWS MCP"
    }


# ============================================================
# MCP TOOLS
# ============================================================

@app.get("/api/tools")
async def get_tools():

    try:

        await get_agent()

        tools = []

        for tool_name in available_tools:

            service_info = AWS_SERVICE_MAP.get(

                tool_name,

                {

                    "service":
                        "AWS",

                    "operation":
                        "MCP Tool"
                }
            )

            tools.append({

                "name":
                    tool_name,

                "server":
                    "aws",

                "server_display":
                    "NeauraBuild AWS MCP",

                "aws_service":
                    service_info[
                        "service"
                    ],

                "aws_operation":
                    service_info[
                        "operation"
                    ]
            })

        return {

            "success":
                True,

            "tools":
                tools
        }

    except Exception as error:

        return {

            "success":
                False,

            "error":
                str(error)
        }


# ============================================================
# CHAT
# ============================================================

@app.post("/api/chat")
async def chat(
    request: ChatRequest
):

    started_at = datetime.utcnow()

    print()
    print("=" * 70)
    print("USER QUESTION")
    print("=" * 70)
    print(
        request.message
    )
    print()

    try:

        # ====================================================
        # GET AGENT
        # ====================================================

        current_agent = await get_agent()

        # ====================================================
        # CALL CLAUDE
        # ====================================================

        result = await current_agent.ainvoke(

            {

                "messages": [

                    {

                        "role":
                            "user",

                        "content":
                            request.message
                    }
                ]
            }
        )

        # ====================================================
        # GET MESSAGES
        # ====================================================

        messages = result.get(

            "messages",

            []
        )

        # ====================================================
        # EXTRACT MCP TRACE
        # ====================================================

        mcp_trace = extract_mcp_trace(
            messages
        )

        # ====================================================
        # CREATE SAFE THINKING SUMMARY
        # ====================================================

        thinking_summary = (
            create_thinking_summary(

                request.message,

                mcp_trace
            )
        )

        # ====================================================
        # FINAL CLAUDE ANSWER
        # ====================================================

        final_response = (
            extract_final_response(
                messages
            )
        )

        # ====================================================
        # DURATION
        # ====================================================

        finished_at = datetime.utcnow()

        duration_ms = int(

            (
                finished_at
                - started_at
            ).total_seconds()
            * 1000
        )

        # ====================================================
        # TERMINAL TRACE
        # ====================================================

        print("=" * 70)
        print("MCP EXECUTION TRACE")
        print("=" * 70)

        if not mcp_trace:

            print(
                "No MCP tools were called."
            )

        else:

            for item in mcp_trace:

                print(

                    f"[{item['sequence']}] "
                    f"{item['server_display']} "
                    f"-> {item['tool']} "
                    f"-> {item['aws_service']} "
                    f"-> {item['aws_operation']} "
                    f"[{item['status'].upper()}]"
                )

        print()

        print("=" * 70)
        print("WHAT CLAUDE DID")
        print("=" * 70)

        for index, step in enumerate(
            thinking_summary,
            start=1
        ):

            print(
                f"{index}. {step}"
            )

        print()

        print("=" * 70)
        print("CLAUDE RESPONSE")
        print("=" * 70)

        print(
            final_response
        )

        print("=" * 70)

        # ====================================================
        # API RESPONSE
        # ====================================================

        return {

            "success":
                True,

            "answer":
                final_response,

            "thinking_summary":
                thinking_summary,

            "mcp_trace":
                mcp_trace,

            "trace_summary": {

                "tool_count":
                    len(mcp_trace),

                "duration_ms":
                    duration_ms,

                "mcp_server":
                    "NeauraBuild AWS MCP"
            },

            "metadata": {

                "aws_region":
                    AWS_REGION,

                "model":
                    "claude-haiku-4-5"
            }
        }

    except Exception as error:

        print()
        print("=" * 70)
        print("ERROR")
        print("=" * 70)

        print(
            repr(error)
        )

        print()

        return {

            "success":
                False,

            "answer":
                "",

            "thinking_summary":
                [],

            "mcp_trace":
                [],

            "error":
                str(error)
        }


# ============================================================
# LOCAL ENTRY POINT
# ============================================================

if __name__ == "__main__":

    import uvicorn

    uvicorn.run(

        "backend.main:app",

        host="127.0.0.1",

        port=8000,

        reload=False
    )