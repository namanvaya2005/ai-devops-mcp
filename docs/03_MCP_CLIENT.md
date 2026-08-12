\# MCP Client — Connecting the AI Agent to AWS Tools



\## 1. Purpose



The MCP Client is responsible for connecting the AI application to the AWS MCP server.



The MCP client does not itself implement the AWS operations.



Instead, it:



1\. Starts the MCP server.

2\. Establishes communication with the server.

3\. Discovers the available MCP tools.

4\. Loads those tools into the application.

5\. Makes the tools available to the LangChain agent.



The basic architecture is:



&#x20;   AI Application

&#x20;        |

&#x20;        v

&#x20;   MCP Client

&#x20;        |

&#x20;        | stdio

&#x20;        v

&#x20;   mcp\_server.py

&#x20;        |

&#x20;        v

&#x20;   AWS MCP Tools

&#x20;        |

&#x20;        v

&#x20;   AWS





\---



\# 2. MCP Client Package



The project uses:



&#x20;   langchain-mcp-adapters



This package provides the integration between MCP tools and LangChain.



The main class used by the project is:



&#x20;   MultiServerMCPClient



This allows the application to connect to one or more MCP servers.



\---



\# 3. Import



The application imports:



&#x20;   from langchain\_mcp\_adapters.client import MultiServerMCPClient



The `MultiServerMCPClient` manages the connection to the MCP server and loads the available tools.



\---



\# 4. Why We Use an MCP Client



The AI model should not directly run:



&#x20;   boto3



or:



&#x20;   aws CLI commands



Instead, the architecture is:



&#x20;   Claude

&#x20;      |

&#x20;      v

&#x20;   LangChain Agent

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





This provides a controlled tool interface between the AI and AWS.



\---



\# 5. AWS MCP Server Configuration



The MCP client is configured with a server definition similar to:



&#x20;   client = MultiServerMCPClient(

&#x20;       {

&#x20;           "aws": {

&#x20;               "transport": "stdio",



&#x20;               "command": sys.executable,



&#x20;               "args": \[

&#x20;                   "-u",

&#x20;                   "mcp\_server.py"

&#x20;               ],



&#x20;               "env": {

&#x20;                   \*\*os.environ,

&#x20;                   "AWS\_PROFILE": AWS\_PROFILE,

&#x20;                   "AWS\_DEFAULT\_REGION": "ap-south-1"

&#x20;               }

&#x20;           }

&#x20;       }

&#x20;   )



This configuration tells the MCP client how to start the AWS MCP server.



\---



\# 6. Server Name



The server is registered under:



&#x20;   "aws"



This is an internal name used by the MCP client configuration.



It represents:



&#x20;   AWS MCP Server



\---



\# 7. Transport



The project uses:



&#x20;   "transport": "stdio"



stdio means:



&#x20;   Standard Input

&#x20;   +

&#x20;   Standard Output



The MCP client starts the MCP server as a subprocess and communicates with it through standard input/output streams.



There is no HTTP port required for the MCP server itself.



\---



\# 8. Why stdio Was Used



The MCP server is a local process.



The architecture is:



&#x20;   Main Python Application

&#x20;            |

&#x20;            | starts

&#x20;            v

&#x20;       mcp\_server.py

&#x20;            |

&#x20;            | stdio

&#x20;            v

&#x20;       MCP messages





This is useful for local development because it avoids having to expose the MCP server as a separate network service.



\---



\# 9. Python Executable



The configuration uses:



&#x20;   command = sys.executable



`sys.executable` points to the Python interpreter currently running the application.



Because the project uses a virtual environment, this normally points to:



&#x20;   .venv\\Scripts\\python.exe



This is important because it ensures that the MCP server is started using the same Python environment containing the project's installed packages.



\---



\# 10. Unbuffered Python



The server arguments include:



&#x20;   "-u"



The command therefore effectively becomes:



&#x20;   python -u mcp\_server.py



The `-u` option enables unbuffered Python output.



This is useful when the parent application is communicating with the subprocess and needs predictable input/output behavior.



\---



\# 11. MCP Server File



The MCP client starts:



&#x20;   mcp\_server.py



The MCP server contains the actual AWS tools.



Those tools include:



&#x20;   list\_ec2\_instances



&#x20;   get\_cloudwatch\_metrics



&#x20;   get\_cloudwatch\_alarms



&#x20;   get\_cloudtrail\_events



&#x20;   get\_aws\_health\_summary



&#x20;   get\_aws\_cost\_summary





The MCP client does not need to duplicate the implementation of these functions.



It only needs to connect to the server and load them.



\---



\# 12. Environment Variables



The MCP client passes environment variables to the MCP server.



The configuration includes:



&#x20;   \*\*os.environ



This preserves the existing environment variables.



It then explicitly provides:



&#x20;   AWS\_PROFILE=neaura-mcp



and:



&#x20;   AWS\_DEFAULT\_REGION=ap-south-1



Therefore the MCP server knows which AWS profile and region to use.



\---



\# 13. AWS Profile



The project uses:



&#x20;   AWS\_PROFILE=neaura-mcp



This tells boto3 which AWS credentials/profile should be used.



The MCP server also explicitly creates a boto3 session using:



&#x20;   profile\_name="neaura-mcp"



Therefore the AWS authentication path is:



&#x20;   MCP Client

&#x20;        |

&#x20;        v

&#x20;   AWS\_PROFILE

&#x20;        |

&#x20;        v

&#x20;   boto3 Session

&#x20;        |

&#x20;        v

&#x20;   AWS Credentials

&#x20;        |

&#x20;        v

&#x20;   AWS APIs





\---



\# 14. AWS Region



The project uses:



&#x20;   AWS\_DEFAULT\_REGION=ap-south-1



The MCP server also has:



&#x20;   AWS\_REGION = "ap-south-1"



Therefore AWS infrastructure queries are directed toward:



&#x20;   Asia Pacific (Mumbai)



\---



\# 15. Loading MCP Tools



After creating the MCP client, the application calls:



&#x20;   tools = await client.get\_tools()



This is one of the most important lines in the project.



It asks the MCP client to:



1\. Connect to the MCP server.

2\. Initialize the MCP session.

3\. Discover available tools.

4\. Convert those tools into objects usable by LangChain.



\---



\# 16. Tool Discovery



The application prints the discovered tools.



Example:



&#x20;   print("\\nMCP tools available:")



&#x20;   for tool in tools:

&#x20;       print(" -", tool.name)



The successful output was:



&#x20;   MCP tools available:



&#x20;   - list\_ec2\_instances

&#x20;   - get\_cloudwatch\_metrics

&#x20;   - get\_cloudwatch\_alarms

&#x20;   - get\_cloudtrail\_events

&#x20;   - get\_aws\_health\_summary

&#x20;   - get\_aws\_cost\_summary



This confirmed that the MCP client was successfully communicating with the AWS MCP server.



\---



\# 17. What get\_tools() Actually Achieves



Before:



&#x20;   MCP Server

&#x20;      |

&#x20;      +-- list\_ec2\_instances

&#x20;      +-- get\_cloudwatch\_metrics

&#x20;      +-- get\_cloudwatch\_alarms

&#x20;      +-- get\_cloudtrail\_events

&#x20;      +-- get\_aws\_health\_summary

&#x20;      +-- get\_aws\_cost\_summary



After:



&#x20;   LangChain Application

&#x20;      |

&#x20;      +-- list\_ec2\_instances

&#x20;      +-- get\_cloudwatch\_metrics

&#x20;      +-- get\_cloudwatch\_alarms

&#x20;      +-- get\_cloudtrail\_events

&#x20;      +-- get\_aws\_health\_summary

&#x20;      +-- get\_aws\_cost\_summary





The tools are now available to the AI agent.



\---



\# 18. MCP Client + LangChain



The tools returned by:



&#x20;   client.get\_tools()



are passed to LangChain.



Conceptually:



&#x20;   tools = await client.get\_tools()



&#x20;   agent = create\_agent(

&#x20;       model=llm,

&#x20;       tools=tools

&#x20;   )





This is where MCP and LangChain connect.



The MCP layer provides the tools.



LangChain provides the agent framework.



Claude provides the reasoning.



\---



\# 19. Complete Tool Calling Flow



Suppose the user asks:



&#x20;   "Show me all my EC2 instances."





The process is:



&#x20;   User

&#x20;     |

&#x20;     v

&#x20;   LangChain Agent

&#x20;     |

&#x20;     v

&#x20;   Claude

&#x20;     |

&#x20;     | decides EC2 data is required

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

&#x20;   boto3

&#x20;     |

&#x20;     v

&#x20;   AWS EC2

&#x20;     |

&#x20;     v

&#x20;   EC2 result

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

&#x20;   Final response





\---



\# 20. Why Claude Does Not Need to Know AWS APIs



Claude does not need to know how to write:



&#x20;   ec2.describe\_instances()



The AI only sees the tool definition.



For example, it can understand that:



&#x20;   list\_ec2\_instances



means:



&#x20;   Get the EC2 instances.



The MCP server handles the implementation.



This separates:



&#x20;   AI reasoning



from:



&#x20;   AWS implementation



\---



\# 21. MCP Tool Schema



When MCP tools are discovered, the client receives information describing the tools.



For example:



&#x20;   Tool name:

&#x20;       get\_cloudwatch\_metrics



&#x20;   Inputs:

&#x20;       instance\_id

&#x20;       hours



The AI can use this information to determine when the tool should be called.



\---



\# 22. Example Tool Decision



User:



&#x20;   "Check CPU usage of my EC2 instance for the last 2 hours."





Claude can reason:



&#x20;   Required information:

&#x20;       EC2 CPU utilization



&#x20;   Required tool:

&#x20;       get\_cloudwatch\_metrics



&#x20;   Required parameters:

&#x20;       instance\_id

&#x20;       hours = 2





The MCP client then facilitates the tool call.



\---



\# 23. Multiple MCP Tools



The client is called:



&#x20;   MultiServerMCPClient



The reason is that the application can potentially connect to multiple MCP servers.



For example:



&#x20;   MCP Client

&#x20;      |

&#x20;      +---- AWS MCP Server

&#x20;      |

&#x20;      +---- GitHub MCP Server

&#x20;      |

&#x20;      +---- Kubernetes MCP Server

&#x20;      |

&#x20;      +---- Monitoring MCP Server





Currently the project uses:



&#x20;   AWS MCP Server



But the architecture can be expanded later.



\---



\# 24. Connection Initialization



When:



&#x20;   await client.get\_tools()



is executed, the client needs to initialize communication with the MCP server.



This is why errors during MCP startup can appear as:



&#x20;   Connection closed



or:



&#x20;   McpError



Such errors usually indicate a problem with:



\- MCP server startup

\- Python environment

\- MCP package compatibility

\- Server import errors

\- Process termination

\- stdio communication



\---



\# 25. Debugging We Performed



During development, the project initially encountered:



&#x20;   ModuleNotFoundError:

&#x20;   No module named 'mcp.server.mcpserver'



This was related to the MCP SDK implementation/version being used.



The installed MCP package was checked using:



&#x20;   python -m pip show mcp



The installed version was:



&#x20;   1.29.0



The server was then updated to use:



&#x20;   from mcp.server.fastmcp import FastMCP



After fixing the MCP server implementation, the client successfully connected.



\---



\# 26. First MCP Client Test



The project used:



&#x20;   python test\_mcp\_client.py



The test successfully returned:



&#x20;   Python:

&#x20;   C:\\...\\ai-devops-mcp\\.venv\\Scripts\\python.exe



&#x20;   Connecting...



&#x20;   TOOLS FOUND:



&#x20;   - hello



&#x20;   Success!





This proved that the basic MCP client/server communication worked.



\---



\# 27. Real AWS MCP Test



The project then used:



&#x20;   python test\_real\_mcp.py



The successful output included:



&#x20;   TOOLS FOUND:



&#x20;   - list\_ec2\_instances

&#x20;   - get\_cloudwatch\_metrics

&#x20;   - get\_cloudwatch\_alarms

&#x20;   - get\_cloudtrail\_events

&#x20;   - get\_aws\_health\_summary

&#x20;   - get\_aws\_cost\_summary



&#x20;   SUCCESS!





This was a major milestone.



It confirmed that the MCP client could connect to the actual AWS MCP server and discover the AWS tools.



\---



\# 28. Difference Between Test and Production Flow



Basic test:



&#x20;   test\_mcp\_client.py

&#x20;         |

&#x20;         v

&#x20;   MCP Server

&#x20;         |

&#x20;         v

&#x20;   hello





Real test:



&#x20;   test\_real\_mcp.py

&#x20;         |

&#x20;         v

&#x20;   AWS MCP Server

&#x20;         |

&#x20;         v

&#x20;   AWS Tools





Application:



&#x20;   aws\_agent.py

&#x20;         |

&#x20;         v

&#x20;   MCP Client

&#x20;         |

&#x20;         v

&#x20;   AWS MCP Server

&#x20;         |

&#x20;         v

&#x20;   AWS

&#x20;         |

&#x20;         v

&#x20;   Claude

&#x20;         |

&#x20;         v

&#x20;   DevOps response



\---



\# 29. MCP Client Errors We Encountered



One important error during development was:



&#x20;   McpError: Connection closed



This occurred while LangChain was trying to initialize the MCP session.



The underlying issue was related to the MCP server/process connection.



The important troubleshooting sequence was:



&#x20;   1. Check MCP package.



&#x20;       python -m pip show mcp



&#x20;   2. Check server directly.



&#x20;       python mcp\_server.py



&#x20;   3. Test MCP client.



&#x20;       python test\_mcp\_client.py



&#x20;   4. Test real AWS MCP.



&#x20;       python test\_real\_mcp.py



This isolated the MCP problem from the AI/Claude problem.



\---



\# 30. Important Debugging Principle



The project was tested layer-by-layer.



Layer 1:



&#x20;   Python environment



Layer 2:



&#x20;   AWS authentication



Layer 3:



&#x20;   MCP server



Layer 4:



&#x20;   MCP client



Layer 5:



&#x20;   AWS MCP tools



Layer 6:



&#x20;   Claude



Layer 7:



&#x20;   LangChain agent



Layer 8:



&#x20;   FastAPI



Layer 9:



&#x20;   Web frontend





This approach makes debugging much easier.



If the MCP test succeeds but Claude fails, the problem is probably not the AWS MCP layer.



If Claude works but the frontend fails, the problem is probably in FastAPI/frontend communication.



\---



\# 31. Security Boundary



The MCP client does not give Claude unrestricted access to AWS.



Claude can only use the tools exposed by the MCP server.



Current tools are read-oriented:



&#x20;   list\_ec2\_instances

&#x20;   get\_cloudwatch\_metrics

&#x20;   get\_cloudwatch\_alarms

&#x20;   get\_cloudtrail\_events

&#x20;   get\_aws\_health\_summary

&#x20;   get\_aws\_cost\_summary



No destructive tools are exposed.



Therefore the MCP server acts as a tool-level security boundary.



\---



\# 32. Why This Architecture Is Useful



Without MCP:



&#x20;   AI

&#x20;     |

&#x20;     v

&#x20;   Custom AWS integration

&#x20;     |

&#x20;     v

&#x20;   AWS





With MCP:



&#x20;   AI

&#x20;     |

&#x20;     v

&#x20;   Standardized MCP tools

&#x20;     |

&#x20;     v

&#x20;   MCP Server

&#x20;     |

&#x20;     v

&#x20;   AWS





The MCP approach makes the tool layer more modular.



The same AI agent can potentially work with different MCP servers without changing the entire agent architecture.



\---



\# 33. MCP Client Commands



Check installed MCP package:



&#x20;   python -m pip show mcp



Check LangChain MCP adapter:



&#x20;   python -m pip show langchain-mcp-adapters



Run basic MCP client test:



&#x20;   python test\_mcp\_client.py



Run real AWS MCP test:



&#x20;   python test\_real\_mcp.py



Run the full AI agent:



&#x20;   python aws\_agent.py



\---



\# 34. Final MCP Client Architecture



&#x20;                        USER

&#x20;                          |

&#x20;                          v

&#x20;                  LangChain Agent

&#x20;                          |

&#x20;                          v

&#x20;                       Claude

&#x20;                          |

&#x20;                    Tool decision

&#x20;                          |

&#x20;                          v

&#x20;                 MultiServerMCPClient

&#x20;                          |

&#x20;                        stdio

&#x20;                          |

&#x20;                          v

&#x20;                   mcp\_server.py

&#x20;                          |

&#x20;            +-------------+-------------+

&#x20;            |             |             |

&#x20;            v             v             v

&#x20;           EC2       CloudWatch      CloudTrail

&#x20;            |             |             |

&#x20;            +-------------+-------------+

&#x20;                          |

&#x20;                          v

&#x20;                        AWS





Cost:



&#x20;                   mcp\_server.py

&#x20;                          |

&#x20;                          v

&#x20;                   Cost Explorer

&#x20;                          |

&#x20;                          v

&#x20;                      AWS billing



\---



\# 35. Key Concepts to Remember



MCP Server:



&#x20;   Provides tools.



MCP Client:



&#x20;   Connects to the server and loads the tools.



LangChain:



&#x20;   Uses the tools inside an agent.



Claude:



&#x20;   Decides which tool is appropriate and generates the final response.



boto3:



&#x20;   Actually communicates with AWS APIs.



AWS:



&#x20;   Provides the infrastructure data.



Therefore:



&#x20;   Claude

&#x20;      ↓

&#x20;   LangChain

&#x20;      ↓

&#x20;   MCP Client

&#x20;      ↓

&#x20;   MCP Server

&#x20;      ↓

&#x20;   boto3

&#x20;      ↓

&#x20;   AWS



\---



\# 36. One-Line Explanation for Each Component



Claude:



&#x20;   AI reasoning engine.



LangChain:



&#x20;   Agent orchestration framework.



MCP Client:



&#x20;   Connects the agent to MCP tools.



MCP Server:



&#x20;   Exposes AWS operations as MCP tools.



boto3:



&#x20;   Python SDK used to call AWS APIs.



AWS:



&#x20;   Source of infrastructure data.



\---



\# 37. Final Understanding



The MCP Client is the connector between the AI agent and the AWS MCP server.



It does not contain the AWS business logic.



The AWS logic lives in:



&#x20;   mcp\_server.py



The AI reasoning lives in:



&#x20;   Claude + LangChain



The MCP connection lives in:



&#x20;   MultiServerMCPClient



The complete relationship is:



&#x20;   AI reasoning

&#x20;         |

&#x20;         v

&#x20;   LangChain Agent

&#x20;         |

&#x20;         v

&#x20;   MCP Client

&#x20;         |

&#x20;         v

&#x20;   MCP Server

&#x20;         |

&#x20;         v

&#x20;   boto3

&#x20;         |

&#x20;         v

&#x20;   AWS

