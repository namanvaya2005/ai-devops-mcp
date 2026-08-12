\# AWS Agent — AI DevOps Orchestrator



\## 1. Purpose



`aws\_agent.py` is the main application that brings together:



\- AWS MCP server

\- MCP client

\- Claude

\- LangChain

\- AWS infrastructure tools



It is responsible for creating the AI DevOps assistant that accepts natural-language AWS questions and uses the available MCP tools to answer them.



The overall flow is:



&#x20;   User

&#x20;     |

&#x20;     v

&#x20;   aws\_agent.py

&#x20;     |

&#x20;     +--------------------+

&#x20;     |                    |

&#x20;     v                    v

&#x20;   Claude            MCP Client

&#x20;                          |

&#x20;                          v

&#x20;                     MCP Server

&#x20;                          |

&#x20;                          v

&#x20;                         AWS





\---



\# 2. Role of aws\_agent.py



The MCP server provides AWS tools.



Claude provides AI reasoning.



The MCP client connects the two.



`aws\_agent.py` orchestrates the complete process.



Therefore:



&#x20;   mcp\_server.py

&#x20;       =

&#x20;   AWS tool provider



&#x20;   MCP Client

&#x20;       =

&#x20;   Tool connector



&#x20;   Claude

&#x20;       =

&#x20;   AI reasoning



&#x20;   aws\_agent.py

&#x20;       =

&#x20;   Application orchestrator





\---



\# 3. Main Components



The application contains the following major stages:



&#x20;   1. Load configuration

&#x20;   2. Connect to AWS MCP

&#x20;   3. Discover MCP tools

&#x20;   4. Initialize Claude

&#x20;   5. Create LangChain agent

&#x20;   6. Provide system instructions

&#x20;   7. Accept user question

&#x20;   8. Invoke agent

&#x20;   9. Allow agent to call MCP tools

&#x20;   10. Receive AWS information

&#x20;   11. Generate final response

&#x20;   12. Display response





\---



\# 4. Imports



The application uses:



&#x20;   import asyncio

&#x20;   import os

&#x20;   import sys



These provide:



\- asynchronous execution

\- environment variable access

\- Python interpreter information





The project also imports:



&#x20;   from langchain\_anthropic import ChatAnthropic



This provides the Claude model integration.





The MCP client is imported using:



&#x20;   from langchain\_mcp\_adapters.client import MultiServerMCPClient





The LangChain agent is created using:



&#x20;   from langchain.agents import create\_agent





\---



\# 5. AWS Configuration



The application defines:



&#x20;   AWS\_PROFILE = "neaura-mcp"



and:



&#x20;   AWS\_REGION = "us-east-1"



However, the MCP subprocess environment explicitly uses:



&#x20;   AWS\_DEFAULT\_REGION = "ap-south-1"



The infrastructure monitoring region is therefore:



&#x20;   ap-south-1



Asia Pacific (Mumbai).





\---



\# 6. Important Region Configuration



There are two concepts in the project that should not be confused.



The infrastructure MCP server uses:



&#x20;   ap-south-1



This is where the EC2, CloudWatch, and related infrastructure information is queried.



Cost Explorer uses:



&#x20;   us-east-1



inside the MCP server because of the AWS Cost Explorer endpoint configuration.



Therefore:



&#x20;   Infrastructure:

&#x20;       ap-south-1



&#x20;   Cost Explorer API:

&#x20;       us-east-1





\---



\# 7. Starting the Application



The main application is started with:



&#x20;   python aws\_agent.py



Expected initial output:



&#x20;   ========================================

&#x20;   NEAURABUILD AI DEVOPS AGENT

&#x20;   ========================================



&#x20;   Connecting to AWS MCP...





\---



\# 8. Connecting to MCP



The application creates:



&#x20;   MultiServerMCPClient



The configuration contains:



&#x20;   "aws": {

&#x20;       "transport": "stdio",

&#x20;       "command": sys.executable,

&#x20;       "args": \[

&#x20;           "-u",

&#x20;           "mcp\_server.py"

&#x20;       ]

&#x20;   }



This tells the application to launch the MCP server using the current Python interpreter.



\---



\# 9. Why sys.executable Is Used



The application uses:



&#x20;   sys.executable



instead of simply:



&#x20;   python



This is important because the project is running inside a virtual environment.



`sys.executable` points to the Python interpreter currently executing the application.



For example:



&#x20;   C:\\Users\\NAMAN VAYA\\ai-devops-mcp\\.venv\\Scripts\\python.exe



This ensures that `mcp\_server.py` runs using the same virtual environment.





\---



\# 10. Environment Passed to MCP



The MCP subprocess receives:



&#x20;   \*\*os.environ



plus:



&#x20;   AWS\_PROFILE



and:



&#x20;   AWS\_DEFAULT\_REGION





This allows the MCP server to inherit the existing environment while ensuring the correct AWS configuration is explicitly provided.





\---



\# 11. Loading Tools



The application calls:



&#x20;   tools = await client.get\_tools()



This connects to the MCP server and discovers its available tools.



The application then prints them:



&#x20;   MCP tools available:



&#x20;   - list\_ec2\_instances

&#x20;   - get\_cloudwatch\_metrics

&#x20;   - get\_cloudwatch\_alarms

&#x20;   - get\_cloudtrail\_events

&#x20;   - get\_aws\_health\_summary

&#x20;   - get\_aws\_cost\_summary





\---



\# 12. Why Tool Discovery Is Important



The AI agent should not have hardcoded copies of the AWS functions.



Instead, the MCP server advertises the available tools.



The client discovers them dynamically.



The flow is:



&#x20;   MCP Server

&#x20;       |

&#x20;       | advertises tools

&#x20;       v

&#x20;   MCP Client

&#x20;       |

&#x20;       | get\_tools()

&#x20;       v

&#x20;   LangChain

&#x20;       |

&#x20;       v

&#x20;   AI Agent





\---



\# 13. Creating Claude



The application initializes Claude using:



&#x20;   llm = ChatAnthropic(

&#x20;       model="claude-haiku-4-5",

&#x20;       temperature=0,

&#x20;       max\_tokens=2000,

&#x20;   )





The model:



&#x20;   claude-haiku-4-5



is used for the AI reasoning layer.





\---



\# 14. Temperature



The application uses:



&#x20;   temperature=0



The goal is to make responses more deterministic.



For infrastructure monitoring, consistent and factual responses are generally preferable to highly creative responses.





\---



\# 15. Maximum Response Tokens



The application uses:



&#x20;   max\_tokens=2000



This limits the maximum generated response length.



This is useful because AWS health reports can otherwise become unnecessarily long.





\---



\# 16. System Prompt



The agent receives a system prompt defining its role:



&#x20;   You are an AWS DevOps monitoring assistant.



The prompt tells the model:



1\. It has access to an AWS MCP server.

2\. It should use MCP tools for AWS information.

3\. It must not invent AWS information.

4\. It must distinguish AWS observations from recommendations.

5\. It has read-only access.

6\. It must never claim that it changed AWS resources.

7\. It should prefer `get\_aws\_health\_summary()` for overall health.

8\. It should use deeper tools when required.

9\. Responses should be concise but useful.





\---



\# 17. Why the System Prompt Matters



The system prompt acts as the operating policy for the AI agent.



For example, if the AI sees:



&#x20;   2 EC2 instances are running



that is an observation.



If the AI says:



&#x20;   Configure a CPU alarm at 70%



that is a recommendation.



The agent should not confuse the two.





\---



\# 18. Read-Only AI



The agent is designed as a monitoring assistant.



It can inspect:



&#x20;   EC2



&#x20;   CloudWatch



&#x20;   CloudTrail



&#x20;   AWS Health



&#x20;   Cost information





It cannot perform operations such as:



&#x20;   stop instance



&#x20;   terminate instance



&#x20;   modify security group



&#x20;   create IAM user



&#x20;   delete resource



The MCP server does not expose those destructive operations.





\---



\# 19. Creating the LangChain Agent



The application calls:



&#x20;   agent = create\_agent(

&#x20;       model=llm,

&#x20;       tools=tools,

&#x20;       system\_prompt=...

&#x20;   )





This creates the AI agent using:



&#x20;   Claude

&#x20;      +

&#x20;   MCP tools

&#x20;      +

&#x20;   System instructions





\---



\# 20. What create\_agent Provides



The agent can:



\- Receive user messages.

\- Ask the model to interpret the request.

\- Determine whether a tool is required.

\- Select an appropriate tool.

\- Supply tool parameters.

\- Receive the tool result.

\- Continue reasoning.

\- Generate a final answer.





\---



\# 21. User Question



The application sends a user question to the agent.



Example:



&#x20;   "Analyze the current health of my AWS environment."





The question is passed as a message:



&#x20;   {

&#x20;       "role": "user",

&#x20;       "content": "..."

&#x20;   }





\---



\# 22. Agent Invocation



The application uses:



&#x20;   await agent.ainvoke(...)



This is asynchronous invocation.



The reason for using asynchronous execution is that MCP communication and model operations involve waiting for external operations.



The application can therefore use Python's:



&#x20;   asyncio





\---



\# 23. Complete Health Check



The application can ask Claude:



&#x20;   Analyze the current health of my AWS environment.



The AI can then use:



&#x20;   get\_aws\_health\_summary



and potentially other tools when deeper information is required.





\---



\# 24. Example — EC2 Query



User:



&#x20;   show me all my ec2 instances





Claude identifies that EC2 information is required.



The agent selects:



&#x20;   list\_ec2\_instances





The flow becomes:



&#x20;   User

&#x20;     |

&#x20;     v

&#x20;   Claude

&#x20;     |

&#x20;     v

&#x20;   list\_ec2\_instances

&#x20;     |

&#x20;     v

&#x20;   MCP Client

&#x20;     |

&#x20;     v

&#x20;   MCP Server

&#x20;     |

&#x20;     v

&#x20;   AWS EC2

&#x20;     |

&#x20;     v

&#x20;   Instance information

&#x20;     |

&#x20;     v

&#x20;   Claude

&#x20;     |

&#x20;     v

&#x20;   Final answer





\---



\# 25. Example — CPU Query



User:



&#x20;   show me CPU utilization of my EC2 instance



Claude identifies that CloudWatch information is required.



Tool:



&#x20;   get\_cloudwatch\_metrics





Required information includes:



&#x20;   instance\_id



and potentially:



&#x20;   hours





The MCP server retrieves CloudWatch data and returns it to the agent.





\---



\# 26. Example — Alarm Query



User:



&#x20;   show me my CloudWatch alarms



Claude can select:



&#x20;   get\_cloudwatch\_alarms





The MCP server retrieves the alarms.



Claude then explains the results to the user.





\---



\# 27. Example — CloudTrail Query



User:



&#x20;   show me recent AWS activity



Claude can select:



&#x20;   get\_cloudtrail\_events





The tool retrieves recent CloudTrail events.



Claude can summarize:



\- Event names

\- AWS services

\- Users

\- Event times

\- Potentially unusual activity





\---



\# 28. Example — Cost Query



User:



&#x20;   show me my AWS costs for the last 7 days



Claude can select:



&#x20;   get\_aws\_cost\_summary





The MCP server retrieves Cost Explorer information.



Claude then converts the raw data into a human-readable summary.





\---



\# 29. Complete AWS Health Check Example



User:



&#x20;   perform a complete AWS health check





The AI may inspect:



&#x20;   EC2



&#x20;   CloudWatch



&#x20;   CloudTrail



&#x20;   AWS Health



&#x20;   Cost





The result can include:



&#x20;   Overall status



&#x20;   Compute status



&#x20;   Monitoring status



&#x20;   Security observations



&#x20;   Cost observations



&#x20;   Recommendations





\---



\# 30. Actual Health Check Result



During testing, the AI successfully produced an AWS health report.



The environment was observed to contain:



&#x20;   2 EC2 instances



Both were:



&#x20;   running



The instances were:



&#x20;   t3.micro





The project also retrieved:



&#x20;   CloudWatch alarm information



&#x20;   CloudTrail activity



&#x20;   AWS cost information





\---



\# 31. Health Analysis Evolution



The health analysis became more sophisticated during development.



An early version returned:



&#x20;   Overall Status: HEALTHY



Later analysis identified additional issues such as:



&#x20;   Zero CloudWatch alarms



&#x20;   Public IP exposure



&#x20;   Root account activity



&#x20;   Isolated CPU spikes



This demonstrates an important concept:



Infrastructure can be operational while still having security or monitoring gaps.



Therefore:



&#x20;   "AWS is running"



does not necessarily mean:



&#x20;   "AWS is optimally configured."





\---



\# 32. AI Recommendations



The AI can generate recommendations based on observed data.



Examples include:



&#x20;   Configure CloudWatch alarms.



&#x20;   Review security group rules.



&#x20;   Investigate root account activity.



&#x20;   Review unusual CloudTrail events.



&#x20;   Consider infrastructure-as-code.



&#x20;   Review backup strategy.





These are recommendations.



The agent must not claim that it performed these changes.





\---



\# 33. AI Output



The application processes the agent result.



The result contains messages generated during the agent execution.



The application can inspect messages and print AI responses.



The goal is to display the final useful DevOps response rather than exposing unnecessary internal implementation details.





\---



\# 34. Interactive CLI Version



The project later evolved into an interactive CLI.



The application displays:



&#x20;   Type your AWS/DevOps question.

&#x20;   Type 'exit' to quit.



Then:



&#x20;   You:





The user can enter questions continuously.



Example:



&#x20;   You: show me all my ec2 instances





The application responds:



&#x20;   AI: Analyzing...





followed by the AWS-aware answer.





\---



\# 35. Interactive Loop



The interactive architecture is:



&#x20;   Start application

&#x20;        |

&#x20;        v

&#x20;   Connect MCP

&#x20;        |

&#x20;        v

&#x20;   Load tools

&#x20;        |

&#x20;        v

&#x20;   Create Claude

&#x20;        |

&#x20;        v

&#x20;   Create agent

&#x20;        |

&#x20;        v

&#x20;   Wait for user input

&#x20;        |

&#x20;        v

&#x20;   User question

&#x20;        |

&#x20;        v

&#x20;   Agent invocation

&#x20;        |

&#x20;        v

&#x20;   AI response

&#x20;        |

&#x20;        +----> Ask another question

&#x20;        |

&#x20;        v

&#x20;       exit

&#x20;        |

&#x20;        v

&#x20;      Stop





\---



\# 36. Exit Command



The CLI supports:



&#x20;   exit





When the user enters:



&#x20;   exit



the interactive loop terminates.





\---



\# 37. Error Handling



The application needs to handle failures from different layers.



Possible failures include:



&#x20;   AWS authentication error



&#x20;   AWS permission error



&#x20;   MCP connection error



&#x20;   MCP server startup error



&#x20;   Anthropic API error



&#x20;   Model availability error



&#x20;   API credit/quota error





The application can report the error instead of silently failing.





\---



\# 38. Anthropic Credit Error



During development, the application eventually returned:



&#x20;   BadRequestError



with:



&#x20;   Your credit balance is too low to access the Anthropic API.

&#x20;   Please go to Plans \& Billing to upgrade or purchase credits.





This means the AI inference provider could no longer process additional requests with the available Anthropic account credit.



The MCP and AWS layers were still functioning.



This distinction is important.





\---



\# 39. Bedrock Error



Before moving to Anthropic, the project used Amazon Bedrock.



Bedrock returned:



&#x20;   ThrottlingException



with:



&#x20;   Too many tokens per day, please wait before trying again.





This led to the decision to use the Anthropic API instead.





\---



\# 40. Model Not Found Error



The first Anthropic model identifier tested was:



&#x20;   claude-3-5-haiku-latest





The API returned:



&#x20;   404



with:



&#x20;   model: claude-3-5-haiku-latest





The project then switched to:



&#x20;   claude-haiku-4-5





This model successfully returned a response during testing.





\---



\# 41. Important Debugging Architecture



The application was debugged layer by layer.



&#x20;   AWS

&#x20;     |

&#x20;     v

&#x20;   MCP Server

&#x20;     |

&#x20;     v

&#x20;   MCP Client

&#x20;     |

&#x20;     v

&#x20;   Claude

&#x20;     |

&#x20;     v

&#x20;   LangChain Agent

&#x20;     |

&#x20;     v

&#x20;   CLI

&#x20;     |

&#x20;     v

&#x20;   FastAPI

&#x20;     |

&#x20;     v

&#x20;   Web UI





This allows errors to be isolated.





\---



\# 42. Main Testing Commands



Test AWS:



&#x20;   python test\_aws.py





Test MCP server:



&#x20;   python test\_mcp\_server.py





Test MCP client:



&#x20;   python test\_mcp\_client.py





Test real AWS MCP:



&#x20;   python test\_real\_mcp.py





Test Bedrock:



&#x20;   python test\_bedrock.py





Test Claude:



&#x20;   python test\_claude.py





Run the complete agent:



&#x20;   python aws\_agent.py





\---



\# 43. Python Environment



The application runs inside:



&#x20;   .venv





Activate it with:



&#x20;   .venv\\Scripts\\activate





The Python executable can be checked with:



&#x20;   where python





or:



&#x20;   python -c "import sys; print(sys.executable)"





The expected interpreter is inside:



&#x20;   .venv\\Scripts\\python.exe





\---



\# 44. Configuration



The application relies on environment configuration such as:



&#x20;   AWS\_PROFILE=neaura-mcp



&#x20;   AWS\_DEFAULT\_REGION=ap-south-1



&#x20;   ANTHROPIC\_API\_KEY=<private>





These values should be kept outside the source code.



The `.env` file should remain local and should be excluded by `.gitignore`.





\---



\# 45. AWS Agent Architecture



The complete architecture is:



&#x20;                        USER

&#x20;                          |

&#x20;                          v

&#x20;                 AWS DevOps Question

&#x20;                          |

&#x20;                          v

&#x20;                   aws\_agent.py

&#x20;                          |

&#x20;                          v

&#x20;                  LangChain Agent

&#x20;                          |

&#x20;                          v

&#x20;                   Claude Haiku

&#x20;                          |

&#x20;                    Tool selection

&#x20;                          |

&#x20;                          v

&#x20;                MCP Client Adapter

&#x20;                          |

&#x20;                          | stdio

&#x20;                          v

&#x20;                   mcp\_server.py

&#x20;                          |

&#x20;                +---------+---------+

&#x20;                |         |         |

&#x20;                v         v         v

&#x20;               EC2   CloudWatch  CloudTrail

&#x20;                |         |         |

&#x20;                +---------+---------+

&#x20;                          |

&#x20;                          v

&#x20;                         AWS

&#x20;                          |

&#x20;                          v

&#x20;                   Structured data

&#x20;                          |

&#x20;                          v

&#x20;                        Claude

&#x20;                          |

&#x20;                          v

&#x20;                   DevOps analysis

&#x20;                          |

&#x20;                          v

&#x20;                         USER





\---



\# 46. Why aws\_agent.py Is Important



The individual components can work independently.



However, `aws\_agent.py` combines them.



Without it:



&#x20;   MCP server

&#x20;       +

&#x20;   Claude



would not automatically become a complete DevOps assistant.



`aws\_agent.py` creates the application workflow.





\---



\# 47. Main Responsibilities



The main responsibilities of `aws\_agent.py` are:



&#x20;   Configuration

&#x20;       ↓

&#x20;   MCP connection

&#x20;       ↓

&#x20;   Tool discovery

&#x20;       ↓

&#x20;   Model initialization

&#x20;       ↓

&#x20;   Agent creation

&#x20;       ↓

&#x20;   User interaction

&#x20;       ↓

&#x20;   Agent invocation

&#x20;       ↓

&#x20;   Response handling





\---



\# 48. From CLI to Web Application



The project initially worked as a command-line application.



Example:



&#x20;   You:

&#x20;   show me all my EC2 instances





The project was then extended with a FastAPI backend.



The architecture became:



&#x20;   Browser

&#x20;      |

&#x20;      v

&#x20;   FastAPI

&#x20;      |

&#x20;      v

&#x20;   AI Agent

&#x20;      |

&#x20;      v

&#x20;   MCP

&#x20;      |

&#x20;      v

&#x20;   AWS





This allowed the same AI DevOps functionality to be used through a web interface.





\---



\# 49. FastAPI Integration



The backend provides an API endpoint:



&#x20;   POST /api/chat





The frontend sends:



&#x20;   user question





The backend then:



&#x20;   1. Receives the question.

&#x20;   2. Loads MCP tools.

&#x20;   3. Sends the question to the AI agent.

&#x20;   4. Waits for the AI response.

&#x20;   5. Returns the response to the frontend.





\---



\# 50. Final Project Architecture



&#x20;   ┌─────────────────────────────┐

&#x20;   │          USER               │

&#x20;   │                             │

&#x20;   │  "Show me my EC2 instances" │

&#x20;   └──────────────┬──────────────┘

&#x20;                  |

&#x20;                  v

&#x20;   ┌─────────────────────────────┐

&#x20;   │       WEB FRONTEND           │

&#x20;   └──────────────┬──────────────┘

&#x20;                  |

&#x20;                  v

&#x20;   ┌─────────────────────────────┐

&#x20;   │       FASTAPI BACKEND        │

&#x20;   └──────────────┬──────────────┘

&#x20;                  |

&#x20;                  v

&#x20;   ┌─────────────────────────────┐

&#x20;   │       AWS AGENT              │

&#x20;   │                             │

&#x20;   │       LangChain             │

&#x20;   │           +                 │

&#x20;   │       Claude                │

&#x20;   └──────────────┬──────────────┘

&#x20;                  |

&#x20;                  v

&#x20;   ┌─────────────────────────────┐

&#x20;   │       MCP CLIENT             │

&#x20;   └──────────────┬──────────────┘

&#x20;                  |

&#x20;                 stdio

&#x20;                  |

&#x20;                  v

&#x20;   ┌─────────────────────────────┐

&#x20;   │       MCP SERVER             │

&#x20;   │                             │

&#x20;   │       AWS Tools             │

&#x20;   └──────────────┬──────────────┘

&#x20;                  |

&#x20;                  v

&#x20;   ┌─────────────────────────────┐

&#x20;   │            AWS              │

&#x20;   │                             │

&#x20;   │ EC2 | CloudWatch | CloudTrail│

&#x20;   │ Health | Cost               │

&#x20;   └─────────────────────────────┘





\---



\# 51. Final Understanding



`aws\_agent.py` is the orchestration layer.



It connects:



&#x20;   User

&#x20;     ↓

&#x20;   Claude

&#x20;     ↓

&#x20;   LangChain

&#x20;     ↓

&#x20;   MCP Client

&#x20;     ↓

&#x20;   MCP Server

&#x20;     ↓

&#x20;   AWS





The important distinction is:



&#x20;   Claude = reasoning



&#x20;   LangChain = agent orchestration



&#x20;   MCP Client = connection to tools



&#x20;   MCP Server = AWS tool provider



&#x20;   boto3 = AWS API communication



&#x20;   AWS = infrastructure data



&#x20;   aws\_agent.py = application orchestration





\---



\# 52. Key Commands



Activate environment:



&#x20;   .venv\\Scripts\\activate





Run AWS agent:



&#x20;   python aws\_agent.py





Test Claude:



&#x20;   python test\_claude.py





Test MCP:



&#x20;   python test\_real\_mcp.py





Run FastAPI:



&#x20;   python -m uvicorn backend.main:app --reload





Check Python interpreter:



&#x20;   python -c "import sys; print(sys.executable)"





Check environment variables:



&#x20;   python -c "from dotenv import load\_dotenv; import os; load\_dotenv(); print('Anthropic key configured:', bool(os.getenv('ANTHROPIC\_API\_KEY'))); print('AWS profile:', os.getenv('AWS\_PROFILE')); print('AWS region:', os.getenv('AWS\_DEFAULT\_REGION'))"





\---



\# 53. Core Concept



The complete project can be summarized as:



&#x20;   Natural Language

&#x20;         ↓

&#x20;   AI Reasoning

&#x20;         ↓

&#x20;   Tool Selection

&#x20;         ↓

&#x20;   MCP

&#x20;         ↓

&#x20;   AWS

&#x20;         ↓

&#x20;   Real Infrastructure Data

&#x20;         ↓

&#x20;   AI Analysis

&#x20;         ↓

&#x20;   DevOps Answer

