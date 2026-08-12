\# Claude + LangChain — AI Reasoning Layer



\## 1. Purpose



This layer is responsible for the AI reasoning in the NeauraBuild AI DevOps project.



The AWS MCP server provides infrastructure tools.



The MCP client connects those tools to the application.



Claude provides the intelligence required to understand the user's question, decide which tools are required, analyze the returned AWS information, and generate the final response.



The architecture is:



&#x20;   User

&#x20;     |

&#x20;     v

&#x20;   LangChain Agent

&#x20;     |

&#x20;     v

&#x20;   Claude Haiku 4.5

&#x20;     |

&#x20;     v

&#x20;   MCP Tools

&#x20;     |

&#x20;     v

&#x20;   AWS

&#x20;     |

&#x20;     v

&#x20;   AWS results

&#x20;     |

&#x20;     v

&#x20;   Claude

&#x20;     |

&#x20;     v

&#x20;   DevOps response





\---



\# 2. AI Provider



The project initially investigated Amazon Bedrock.



Bedrock was eventually not used as the primary AI inference provider because the API returned a token throttling error:



&#x20;   ThrottlingException



&#x20;   Too many tokens per day, please wait before trying again.



The project therefore moved to the Anthropic API.



Current provider:



&#x20;   Anthropic



Current model:



&#x20;   claude-haiku-4-5





\---



\# 3. Anthropic Package



The project uses the LangChain Anthropic integration.



Import:



&#x20;   from langchain\_anthropic import ChatAnthropic



This package provides the LangChain interface to Anthropic's Claude models.





\---



\# 4. Creating the Claude Model



The model is initialized using:



&#x20;   llm = ChatAnthropic(

&#x20;       model="claude-haiku-4-5",

&#x20;       temperature=0,

&#x20;       max\_tokens=2000,

&#x20;   )





\---



\# 5. Model Parameter — model



The project uses:



&#x20;   model="claude-haiku-4-5"



This identifies the Claude model that receives the prompts and generates responses.





\---



\# 6. Model Parameter — temperature



The project uses:



&#x20;   temperature=0



Temperature controls how much variation/randomness is introduced into generated responses.



A value of zero is appropriate for this project because the application is intended to provide consistent DevOps analysis rather than creative writing.



The goal is:



&#x20;   predictable

&#x20;   factual

&#x20;   infrastructure-focused



responses.





\---



\# 7. Model Parameter — max\_tokens



The project uses:



&#x20;   max\_tokens=2000



This controls the maximum size of the model's generated response.



The value is useful for preventing unnecessarily large DevOps reports.





\---



\# 8. Anthropic API Authentication



The API key is stored in:



&#x20;   .env



The environment variable is:



&#x20;   ANTHROPIC\_API\_KEY



The application should load the key from the environment rather than hardcoding it into Python source code.



Example:



&#x20;   ANTHROPIC\_API\_KEY=<private>





IMPORTANT:



Never commit the real API key to GitHub.





\---



\# 9. Verifying the API Key



The project used:



&#x20;   python -c "from dotenv import load\_dotenv; import os; load\_dotenv(); print('Anthropic key configured:', bool(os.getenv('ANTHROPIC\_API\_KEY'))); print('AWS profile:', os.getenv('AWS\_PROFILE')); print('AWS region:', os.getenv('AWS\_DEFAULT\_REGION'))"



The expected output was:



&#x20;   Anthropic key configured: True



&#x20;   AWS profile: neaura-mcp



&#x20;   AWS region: ap-south-1





The command intentionally checks whether the key exists without printing the actual secret.





\---



\# 10. Direct Claude Test



Before connecting Claude to the complete AWS agent, the project tested Claude independently.



Command:



&#x20;   python test\_claude.py



This is an important debugging strategy.



The AI model was tested separately before combining:



&#x20;   Claude

&#x20;   +

&#x20;   LangChain

&#x20;   +

&#x20;   MCP

&#x20;   +

&#x20;   AWS





\---



\# 11. Earlier Model Error



The project initially attempted to use:



&#x20;   claude-3-5-haiku-latest



The API returned:



&#x20;   404



and:



&#x20;   model: claude-3-5-haiku-latest



This indicated that the requested model identifier was not available for the API configuration being used.



The project subsequently used:



&#x20;   claude-haiku-4-5



which successfully produced a response.



Example successful response:



&#x20;   # AWS CloudWatch



&#x20;   AWS CloudWatch is a monitoring and observability service...





This confirmed that direct Anthropic API connectivity was working.





\---



\# 12. LangChain



LangChain is used to connect the AI model and the MCP tools.



The project uses LangChain's agent functionality.



The relevant import is:



&#x20;   from langchain.agents import create\_agent





\---



\# 13. Creating the Agent



The project creates the agent using:



&#x20;   agent = create\_agent(

&#x20;       model=llm,

&#x20;       tools=tools,

&#x20;       system\_prompt=...

&#x20;   )





This combines:



&#x20;   Claude model



with:



&#x20;   MCP tools



and:



&#x20;   System instructions





\---



\# 14. Why an Agent Is Needed



A normal LLM can answer questions based on the information already provided to it.



An agent can decide when external tools are required.



For example:



User:



&#x20;   show me all my EC2 instances



Claude can determine:



&#x20;   AWS infrastructure information is required.



Then it can select:



&#x20;   list\_ec2\_instances





Another example:



User:



&#x20;   check CPU utilization of my EC2 instance



Claude can determine:



&#x20;   CloudWatch information is required.



Then it can use:



&#x20;   get\_cloudwatch\_metrics





This is the main reason the project uses an agent architecture.





\---



\# 15. System Prompt



The agent receives a system prompt that defines its role.



The project defines the agent as:



&#x20;   You are an AWS DevOps monitoring assistant.



The prompt explains that the agent:



\- Has access to an AWS MCP server.

\- Should analyze AWS infrastructure using MCP tools.

\- Must not invent AWS information.

\- Must distinguish observed AWS data from recommendations.

\- Has read-only AWS access.

\- Must not claim that it changed AWS resources.

\- Should prefer the AWS health summary for overall health analysis.

\- Should use deeper investigation tools when necessary.





\---



\# 16. Why the System Prompt Is Important



The system prompt establishes the operating rules of the AI.



Without these instructions, the model might:



\- Make assumptions about AWS infrastructure.

\- Present recommendations as facts.

\- Claim that it changed resources.

\- Ignore available tools.

\- Give overly generic responses.



The system prompt therefore establishes the desired behavior of the DevOps assistant.





\---



\# 17. Read-Only Rule



One of the most important system instructions is that the AWS environment is read-only.



The agent should never claim:



&#x20;   "I stopped the EC2 instance."



or:



&#x20;   "I changed the security group."



because the MCP server does not expose those operations.



The agent should instead say something like:



&#x20;   "The security group should be reviewed."



or:



&#x20;   "I recommend restricting inbound access."





\---



\# 18. Observed Data vs Recommendations



The system prompt requires the agent to distinguish between:



&#x20;   Observed AWS data



and:



&#x20;   AI recommendations





Example:



Observed:



&#x20;   2 EC2 instances are running.



Recommendation:



&#x20;   Consider configuring CloudWatch CPU alarms.





These are different categories and should not be mixed.





\---



\# 19. MCP Tools Passed to LangChain



The tools are loaded through:



&#x20;   tools = await client.get\_tools()



The resulting tools are passed to:



&#x20;   create\_agent()



Conceptually:



&#x20;   MCP Server

&#x20;        |

&#x20;        v

&#x20;   MCP Client

&#x20;        |

&#x20;        v

&#x20;   get\_tools()

&#x20;        |

&#x20;        v

&#x20;   LangChain

&#x20;        |

&#x20;        v

&#x20;   Claude Agent





\---



\# 20. Agent Invocation



The application invokes the agent asynchronously:



&#x20;   result = await agent.ainvoke(

&#x20;       {

&#x20;           "messages": \[

&#x20;               {

&#x20;                   "role": "user",

&#x20;                   "content": "..."

&#x20;               }

&#x20;           ]

&#x20;       }

&#x20;   )





The user's question is provided as a message.



The agent then decides whether it needs to use one or more MCP tools.





\---



\# 21. Example — EC2 Question



User:



&#x20;   show me all my EC2 instances





The reasoning flow is:



&#x20;   User question

&#x20;       |

&#x20;       v

&#x20;   Claude

&#x20;       |

&#x20;       v

&#x20;   Determine required information

&#x20;       |

&#x20;       v

&#x20;   list\_ec2\_instances

&#x20;       |

&#x20;       v

&#x20;   MCP

&#x20;       |

&#x20;       v

&#x20;   AWS EC2

&#x20;       |

&#x20;       v

&#x20;   EC2 data

&#x20;       |

&#x20;       v

&#x20;   Claude

&#x20;       |

&#x20;       v

&#x20;   Final response





The final response can contain:



&#x20;   Instance ID

&#x20;   State

&#x20;   Instance type

&#x20;   Private IP

&#x20;   Public IP





\---



\# 22. Example — Complete Health Check



User:



&#x20;   perform a complete AWS health check





Claude can use:



&#x20;   get\_aws\_health\_summary



and, when deeper analysis is required:



&#x20;   list\_ec2\_instances



&#x20;   get\_cloudwatch\_metrics



&#x20;   get\_cloudwatch\_alarms



&#x20;   get\_cloudtrail\_events



&#x20;   get\_aws\_cost\_summary





The resulting information can then be combined into a DevOps report.





\---



\# 23. Tool Selection



The AI decides which tool is appropriate based on the user's question.



Example:



| User Question | Appropriate Tool |

|---|---|

| Show EC2 instances | list\_ec2\_instances |

| Check CPU | get\_cloudwatch\_metrics |

| Check alarms | get\_cloudwatch\_alarms |

| Check API activity | get\_cloudtrail\_events |

| Overall health | get\_aws\_health\_summary |

| Check costs | get\_aws\_cost\_summary |





\---



\# 24. Multiple Tool Calls



The agent can use more than one tool when required.



For example:



&#x20;   "Give me a complete AWS health and cost report."



The agent may need:



&#x20;   get\_aws\_health\_summary



and:



&#x20;   get\_aws\_cost\_summary





The AI then combines the results into one response.





\---



\# 25. AI Does Not Directly Access AWS



A critical architectural principle is:



&#x20;   Claude

&#x20;      |

&#x20;      X

&#x20;      |

&#x20;   Direct AWS access



is NOT the architecture.



Instead:



&#x20;   Claude

&#x20;      |

&#x20;      v

&#x20;   LangChain

&#x20;      |

&#x20;      v

&#x20;   MCP Client

&#x20;      |

&#x20;      v

&#x20;   MCP Server

&#x20;      |

&#x20;      v

&#x20;   boto3

&#x20;      |

&#x20;      v

&#x20;   AWS





This means AWS access is controlled by the MCP server.





\---



\# 26. Why LangChain Is Useful



LangChain provides the orchestration layer between the model and tools.



It handles concepts such as:



\- Agent creation

\- Tool integration

\- Message handling

\- Model invocation

\- Tool execution flow

\- Agent state





The project therefore does not need to manually implement every tool-selection step.





\---



\# 27. AI Response Flow



The complete AI reasoning cycle is:



&#x20;   1. User asks a question.



&#x20;   2. LangChain sends the request to Claude.



&#x20;   3. Claude determines whether AWS data is required.



&#x20;   4. Claude selects an appropriate MCP tool.



&#x20;   5. MCP client sends the tool request.



&#x20;   6. MCP server executes the Python function.



&#x20;   7. boto3 calls AWS.



&#x20;   8. AWS returns the requested data.



&#x20;   9. MCP returns the structured result.



&#x20;   10. Claude analyzes the result.



&#x20;   11. Claude produces the final DevOps response.



&#x20;   12. The application displays the response.





\---



\# 28. Example Complete Request



Question:



&#x20;   "Show me all my EC2 instances."





Architecture:



&#x20;                   USER

&#x20;                     |

&#x20;                     v

&#x20;                 QUESTION

&#x20;                     |

&#x20;                     v

&#x20;              LANGCHAIN AGENT

&#x20;                     |

&#x20;                     v

&#x20;                   CLAUDE

&#x20;                     |

&#x20;               Tool selection

&#x20;                     |

&#x20;                     v

&#x20;           list\_ec2\_instances

&#x20;                     |

&#x20;                     v

&#x20;               MCP CLIENT

&#x20;                     |

&#x20;                     v

&#x20;               MCP SERVER

&#x20;                     |

&#x20;                     v

&#x20;                  boto3

&#x20;                     |

&#x20;                     v

&#x20;                 AWS EC2

&#x20;                     |

&#x20;                     v

&#x20;              EC2 information

&#x20;                     |

&#x20;                     v

&#x20;                   Claude

&#x20;                     |

&#x20;                     v

&#x20;              Final response

&#x20;                     |

&#x20;                     v

&#x20;                    USER





\---



\# 29. Health Analysis Example



Question:



&#x20;   "Perform a complete AWS health check."





The AI can analyze:



&#x20;   EC2

&#x20;   CloudWatch

&#x20;   CloudTrail

&#x20;   AWS Health

&#x20;   Cost





The final response can categorize findings into:



&#x20;   HEALTHY

&#x20;   MEDIUM

&#x20;   HIGH

&#x20;   LOW





The model should base findings on actual tool results rather than inventing information.





\---



\# 30. Important Limitation



The AI model itself does not automatically know the current state of the AWS infrastructure.



It must use the MCP tools to retrieve current AWS information.



Therefore:



&#x20;   Current AWS question

&#x20;         |

&#x20;         v

&#x20;   MCP tool call

&#x20;         |

&#x20;         v

&#x20;   Current AWS data

&#x20;         |

&#x20;         v

&#x20;   AI analysis





If a tool is not called, the model should not pretend that it observed current AWS infrastructure information.





\---



\# 31. Anthropic API Credit Issue



During development, the application successfully connected to the AWS MCP server and discovered all six tools.



However, the Anthropic API later returned:



&#x20;   BadRequestError



with:



&#x20;   Your credit balance is too low to access the Anthropic API.

&#x20;   Please go to Plans \& Billing to upgrade or purchase credits.





This is an Anthropic API account/credit limitation.



It is not an MCP connection failure.



It is not an AWS credential failure.



It is not an EC2 failure.





\---



\# 32. Distinguishing the Different Failures



The project encountered several different types of failures.



\### Bedrock



&#x20;   ThrottlingException



&#x20;   Too many tokens per day



This affected the Bedrock AI inference layer.





\### Anthropic



&#x20;   credit balance is too low



This affected the Anthropic API inference layer.





\### MCP



&#x20;   Connection closed



This affected MCP client/server communication during earlier development.





\### AWS



AWS authentication or permission problems would occur at the boto3/AWS API layer.





The important debugging principle is to identify which layer generated the error.





\---



\# 33. API Cost Separation



There are separate cost systems:



&#x20;   AWS

&#x20;     |

&#x20;     +-- EC2

&#x20;     +-- CloudWatch

&#x20;     +-- CloudTrail

&#x20;     +-- Cost Explorer

&#x20;     +-- other AWS services





and:



&#x20;   Anthropic

&#x20;     |

&#x20;     +-- Claude API

&#x20;     +-- API tokens

&#x20;     +-- API credits





Anthropic API usage is not the same thing as AWS infrastructure billing.





\---



\# 34. Claude API Testing Command



Direct Claude test:



&#x20;   python test\_claude.py





This should be used when troubleshooting the Claude API independently from:



&#x20;   MCP



&#x20;   AWS



&#x20;   FastAPI



&#x20;   Frontend





\---



\# 35. Main Agent Testing Command



The complete CLI agent is started with:



&#x20;   python aws\_agent.py





This tests:



&#x20;   MCP Client

&#x20;      +

&#x20;   MCP Server

&#x20;      +

&#x20;   AWS

&#x20;      +

&#x20;   Claude

&#x20;      +

&#x20;   LangChain





\---



\# 36. API Environment Verification



Command:



&#x20;   python -c "from dotenv import load\_dotenv; import os; load\_dotenv(); print('Anthropic key configured:', bool(os.getenv('ANTHROPIC\_API\_KEY'))); print('AWS profile:', os.getenv('AWS\_PROFILE')); print('AWS region:', os.getenv('AWS\_DEFAULT\_REGION'))"





This verifies that:



&#x20;   ANTHROPIC\_API\_KEY



exists.



It also verifies:



&#x20;   AWS\_PROFILE



and:



&#x20;   AWS\_DEFAULT\_REGION





\---



\# 37. Important Security Rule



Never write:



&#x20;   ANTHROPIC\_API\_KEY="sk-ant-..."



directly into a Python file.



Do not commit the `.env` file.



Do not publish the API key on GitHub.



Do not put the API key into frontend JavaScript.



The API key belongs on the server side.





\---



\# 38. Why the API Key Must Stay in the Backend



Correct architecture:



&#x20;   Browser

&#x20;      |

&#x20;      | user question

&#x20;      v

&#x20;   FastAPI

&#x20;      |

&#x20;      v

&#x20;   Anthropic API

&#x20;      |

&#x20;      v

&#x20;   Claude





The browser should NOT contain:



&#x20;   ANTHROPIC\_API\_KEY





Otherwise anyone inspecting the web application could potentially retrieve the key.





\---



\# 39. Current AI Architecture



The current complete AI stack is:



&#x20;   User

&#x20;     |

&#x20;     v

&#x20;   Web / CLI

&#x20;     |

&#x20;     v

&#x20;   FastAPI / Agent

&#x20;     |

&#x20;     v

&#x20;   LangChain

&#x20;     |

&#x20;     v

&#x20;   Claude Haiku 4.5

&#x20;     |

&#x20;     v

&#x20;   MCP Client

&#x20;     |

&#x20;     v

&#x20;   AWS MCP Server

&#x20;     |

&#x20;     v

&#x20;   boto3

&#x20;     |

&#x20;     v

&#x20;   AWS





\---



\# 40. Key Concepts to Learn



\## LLM



Large Language Model.



In this project:



&#x20;   Claude





\## Agent



An LLM-based system that can decide when to use external tools.



In this project:



&#x20;   LangChain create\_agent()





\## Tool



A function the agent can invoke.



In this project:



&#x20;   MCP tools





\## MCP



A protocol that allows AI applications to communicate with external tools and data sources.





\## LangChain



The framework used to connect the model, agent logic, and tools.





\## Anthropic API



The API used to access Claude.





\---



\# 41. Most Important Code Relationship



The critical relationship is:



&#x20;   llm = ChatAnthropic(

&#x20;       model="claude-haiku-4-5",

&#x20;       temperature=0,

&#x20;       max\_tokens=2000,

&#x20;   )





Then:



&#x20;   tools = await client.get\_tools()





Then:



&#x20;   agent = create\_agent(

&#x20;       model=llm,

&#x20;       tools=tools,

&#x20;       system\_prompt=...

&#x20;   )





Then:



&#x20;   result = await agent.ainvoke(...)





These four stages represent the core AI agent implementation:



&#x20;   1. Create model

&#x20;   2. Load tools

&#x20;   3. Create agent

&#x20;   4. Invoke agent





\---



\# 42. Development Timeline



The AI layer evolved approximately as follows:



&#x20;   1. AWS MCP server created.



&#x20;   2. MCP client tested.



&#x20;   3. Real AWS tools discovered.



&#x20;   4. Amazon Bedrock investigated.



&#x20;   5. Bedrock throttling encountered.



&#x20;   6. Anthropic API selected.



&#x20;   7. Initial Claude model identifier tested.



&#x20;   8. Model-not-found error encountered.



&#x20;   9. Claude Haiku 4.5 tested successfully.



&#x20;   10. Claude connected to LangChain.



&#x20;   11. LangChain agent connected to MCP tools.



&#x20;   12. Complete AWS health analysis successfully generated.



&#x20;   13. FastAPI backend was added.



&#x20;   14. Web interface was connected to the backend.





\---



\# 43. Final Architecture



&#x20;                        USER

&#x20;                          |

&#x20;                          v

&#x20;                 Web / CLI Interface

&#x20;                          |

&#x20;                          v

&#x20;                   FastAPI Backend

&#x20;                          |

&#x20;                          v

&#x20;                   LangChain Agent

&#x20;                          |

&#x20;                          v

&#x20;                 Claude Haiku 4.5

&#x20;                          |

&#x20;                    Tool selection

&#x20;                          |

&#x20;                          v

&#x20;                MultiServerMCPClient

&#x20;                          |

&#x20;                          | stdio

&#x20;                          v

&#x20;                   AWS MCP Server

&#x20;                          |

&#x20;                          v

&#x20;                        boto3

&#x20;                          |

&#x20;         +----------------+----------------+

&#x20;         |                |                |

&#x20;         v                v                v

&#x20;        EC2          CloudWatch        CloudTrail

&#x20;         |                |                |

&#x20;         +----------------+----------------+

&#x20;                          |

&#x20;                          v

&#x20;                        AWS

&#x20;                          |

&#x20;                          v

&#x20;                    Structured data

&#x20;                          |

&#x20;                          v

&#x20;                        Claude

&#x20;                          |

&#x20;                          v

&#x20;                   DevOps Analysis

&#x20;                          |

&#x20;                          v

&#x20;                        USER





\---



\# 44. Final Understanding



The AI layer does not replace AWS monitoring tools.



Instead, it adds an intelligence layer on top of them.



Traditional approach:



&#x20;   User

&#x20;     |

&#x20;     v

&#x20;   AWS Console

&#x20;     |

&#x20;     v

&#x20;   Manually inspect resources

&#x20;     |

&#x20;     v

&#x20;   Manually interpret results





AI DevOps approach:



&#x20;   User

&#x20;     |

&#x20;     v

&#x20;   Natural language question

&#x20;     |

&#x20;     v

&#x20;   Claude

&#x20;     |

&#x20;     v

&#x20;   MCP tools

&#x20;     |

&#x20;     v

&#x20;   AWS

&#x20;     |

&#x20;     v

&#x20;   Automated analysis

&#x20;     |

&#x20;     v

&#x20;   DevOps response





The project therefore combines:



&#x20;   AWS

&#x20;   +

&#x20;   MCP

&#x20;   +

&#x20;   LangChain

&#x20;   +

&#x20;   Claude

&#x20;   +

&#x20;   FastAPI

&#x20;   +

&#x20;   Web UI



to create an AI-assisted AWS infrastructure monitoring system.

