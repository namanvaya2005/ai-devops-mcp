\# MCP Server — AWS Infrastructure Integration



\## 1. Purpose



`mcp\_server.py` is the AWS MCP server for the NeauraBuild AI DevOps project.



Its job is to expose AWS infrastructure operations as MCP tools.



The AI agent does not directly execute AWS APIs.



Instead:



&#x20;   AI Agent

&#x20;       |

&#x20;       v

&#x20;   MCP Client

&#x20;       |

&#x20;       v

&#x20;   MCP Server

&#x20;       |

&#x20;       v

&#x20;   boto3

&#x20;       |

&#x20;       v

&#x20;   AWS APIs



This creates a controlled interface between the AI system and AWS.



\---



\# 2. Technologies Used



The MCP server uses:



\- Python

\- Model Context Protocol (MCP)

\- FastMCP

\- boto3

\- AWS APIs

\- datetime

\- AWS CLI profile authentication



The main imports are:



&#x20;   from mcp.server.fastmcp import FastMCP

&#x20;   import boto3

&#x20;   from datetime import datetime, timedelta, timezone



\---



\# 3. FastMCP



The server imports:



&#x20;   from mcp.server.fastmcp import FastMCP



`FastMCP` provides the framework used to create the MCP server and expose Python functions as MCP tools.



The server is initialized with:



&#x20;   mcp = FastMCP("NeauraBuild AWS MCP")



This gives the MCP server the name:



&#x20;   NeauraBuild AWS MCP



\---



\# 4. AWS Configuration



The project uses the AWS profile:



&#x20;   AWS\_PROFILE = "neaura-mcp"



The AWS region is:



&#x20;   AWS\_REGION = "ap-south-1"



This means the infrastructure being monitored is intended to be queried in:



&#x20;   Asia Pacific (Mumbai)



The boto3 session is created using:



&#x20;   session = boto3.Session(

&#x20;       profile\_name=AWS\_PROFILE,

&#x20;       region\_name=AWS\_REGION

&#x20;   )



This means the application explicitly selects:



\- AWS profile: `neaura-mcp`

\- AWS region: `ap-south-1`



\---



\# 5. AWS Service Clients



The server creates separate boto3 clients for the AWS services required by the project.



EC2:



&#x20;   ec2 = session.client("ec2")



CloudWatch:



&#x20;   cloudwatch = session.client("cloudwatch")



CloudTrail:



&#x20;   cloudtrail = session.client("cloudtrail")



Cost Explorer:



&#x20;   ce = session.client("ce", region\_name="us-east-1")



Important:



AWS Cost Explorer uses the `us-east-1` endpoint even though the infrastructure being monitored is in `ap-south-1`.



Therefore:



&#x20;   Infrastructure region = ap-south-1



&#x20;   Cost Explorer client region = us-east-1



\---



\# 6. MCP Tool Concept



A normal Python function becomes an MCP tool using:



&#x20;   @mcp.tool()



For example:



&#x20;   @mcp.tool()

&#x20;   def list\_ec2\_instances():



The decorator tells FastMCP that this function should be exposed to MCP clients.



The AI agent can therefore discover and call the function.



\---



\# 7. Tool 1 — list\_ec2\_instances



Function:



&#x20;   list\_ec2\_instances()



Purpose:



Returns information about EC2 instances.



The tool is defined as:



&#x20;   @mcp.tool()

&#x20;   def list\_ec2\_instances() -> list\[dict]:



It calls:



&#x20;   ec2.describe\_instances()



This is the AWS EC2 API used to retrieve instance information.



\---



\# 8. EC2 Response Processing



AWS returns EC2 information inside:



&#x20;   Reservations



and:



&#x20;   Instances



The code loops through these structures:



&#x20;   for reservation in response\["Reservations"]:

&#x20;       for instance in reservation\["Instances"]:



The server extracts:



&#x20;   InstanceId

&#x20;   State

&#x20;   InstanceType

&#x20;   PrivateIpAddress

&#x20;   PublicIpAddress



The returned structure is simplified into:



&#x20;   {

&#x20;       "instance\_id": "...",

&#x20;       "state": "...",

&#x20;       "instance\_type": "...",

&#x20;       "private\_ip": "...",

&#x20;       "public\_ip": "..."

&#x20;   }



This makes the AWS data easier for the AI model to understand.



\---



\# 9. Handling Missing IP Addresses



Private and public IP addresses may not exist for every EC2 instance.



The code therefore uses:



&#x20;   instance.get("PrivateIpAddress", "N/A")



and:



&#x20;   instance.get("PublicIpAddress", "N/A")



If an IP address does not exist, the response contains:



&#x20;   N/A



instead of generating an error.



\---



\# 10. EC2 Error Handling



The tool uses:



&#x20;   try:

&#x20;       ...

&#x20;   except Exception as error:

&#x20;       return \[{"error": str(error)}]



If AWS returns an error, the tool returns the error information rather than crashing the entire MCP server.



\---



\# 11. Tool 2 — get\_cloudwatch\_metrics



Function:



&#x20;   get\_cloudwatch\_metrics(

&#x20;       instance\_id: str,

&#x20;       hours: int = 1

&#x20;   )



Purpose:



Retrieves EC2 CPU utilization from CloudWatch.



The user/AI provides:



&#x20;   instance\_id



and optionally:



&#x20;   hours



The default lookback period is:



&#x20;   1 hour



\---



\# 12. CloudWatch Time Range



The server calculates:



&#x20;   end\_time = datetime.now(timezone.utc)



Then:



&#x20;   start\_time = end\_time - timedelta(hours=hours)



This creates a UTC time window.



Example:



If:



&#x20;   hours = 2



then the server requests approximately the previous two hours of CloudWatch data.



\---



\# 13. CPU Metric



The CloudWatch API request uses:



&#x20;   Namespace="AWS/EC2"



&#x20;   MetricName="CPUUtilization"



The instance is selected using:



&#x20;   Dimensions=\[

&#x20;       {

&#x20;           "Name": "InstanceId",

&#x20;           "Value": instance\_id

&#x20;       }

&#x20;   ]



The server requests:



&#x20;   Average



and:



&#x20;   Maximum



CPU utilization.



\---



\# 14. CloudWatch Period



The metric period is:



&#x20;   Period=300



300 seconds equals:



&#x20;   5 minutes



Therefore, the server retrieves CPU statistics in five-minute intervals.



\---



\# 15. CPU Output



Each CloudWatch datapoint is converted into:



&#x20;   {

&#x20;       "timestamp": "...",

&#x20;       "average\_cpu": ...,

&#x20;       "maximum\_cpu": ...

&#x20;   }



The values are rounded to two decimal places.



The datapoints are then sorted with the newest timestamp first.



\---



\# 16. Tool 3 — get\_cloudwatch\_alarms



Function:



&#x20;   get\_cloudwatch\_alarms()



Purpose:



Retrieves CloudWatch alarms.



The server calls:



&#x20;   cloudwatch.describe\_alarms()



It processes both:



&#x20;   MetricAlarms



and:



&#x20;   CompositeAlarms



\---



\# 17. Metric Alarm Information



For metric alarms, the server extracts:



&#x20;   alarm\_name

&#x20;   state

&#x20;   reason

&#x20;   metric

&#x20;   namespace



Example structure:



&#x20;   {

&#x20;       "alarm\_name": "...",

&#x20;       "state": "...",

&#x20;       "reason": "...",

&#x20;       "metric": "...",

&#x20;       "namespace": "..."

&#x20;   }



\---



\# 18. Composite Alarm Information



For composite alarms, the server extracts:



&#x20;   alarm\_name

&#x20;   state

&#x20;   reason



The final response contains:



&#x20;   {

&#x20;       "metric\_alarms": \[...],

&#x20;       "composite\_alarms": \[...]

&#x20;   }



\---



\# 19. Tool 4 — get\_cloudtrail\_events



Function:



&#x20;   get\_cloudtrail\_events(

&#x20;       hours: int = 1,

&#x20;       max\_events: int = 20

&#x20;   )



Purpose:



Retrieves recent AWS API activity from CloudTrail.



Default values:



&#x20;   hours = 1



&#x20;   max\_events = 20



\---



\# 20. CloudTrail Safety Limits



The code restricts the requested period:



&#x20;   hours = max(1, min(hours, 24))



Therefore the maximum lookback is:



&#x20;   24 hours



The number of events is also restricted:



&#x20;   max\_events = max(1, min(max\_events, 50))



Therefore:



&#x20;   minimum events = 1



&#x20;   maximum events = 50



This prevents excessively large requests.



\---



\# 21. CloudTrail API



The server calls:



&#x20;   cloudtrail.lookup\_events()



with:



&#x20;   StartTime

&#x20;   EndTime

&#x20;   MaxResults



The server therefore retrieves recent CloudTrail activity within the requested period.



\---



\# 22. CloudTrail Output



The server extracts:



&#x20;   EventId

&#x20;   EventName

&#x20;   EventSource

&#x20;   Username

&#x20;   EventTime

&#x20;   Resources



The final event structure is simplified for the AI agent.



\---



\# 23. Tool 5 — get\_aws\_health\_summary



Function:



&#x20;   get\_aws\_health\_summary()



Purpose:



Provides a consolidated AWS operational health summary.



This is the most important high-level MCP tool.



It combines information from:



&#x20;   EC2



&#x20;   CloudWatch



&#x20;   CloudTrail



The process is:



&#x20;   EC2

&#x20;     |

&#x20;     v

&#x20;   CloudWatch

&#x20;     |

&#x20;     v

&#x20;   CloudTrail

&#x20;     |

&#x20;     v

&#x20;   Health Summary



\---



\# 24. Health Summary — EC2



The function calls:



&#x20;   ec2.describe\_instances()



It builds a list of instances containing:



&#x20;   instance\_id

&#x20;   state

&#x20;   instance\_type

&#x20;   private\_ip

&#x20;   public\_ip



\---



\# 25. Health Summary — CloudWatch



The function calls:



&#x20;   cloudwatch.describe\_alarms()



It extracts metric alarms.



Each alarm contains:



&#x20;   alarm\_name

&#x20;   state

&#x20;   reason



\---



\# 26. Health Summary — CloudTrail



The health summary checks the previous:



&#x20;   1 hour



of CloudTrail activity.



It calls:



&#x20;   cloudtrail.lookup\_events()



The maximum number of events requested is:



&#x20;   20



The summary extracts:



&#x20;   event\_name

&#x20;   event\_source

&#x20;   username

&#x20;   event\_time



\---



\# 27. Health Counts



The health function calculates:



&#x20;   running\_instances



&#x20;   stopped\_instances



&#x20;   alarm\_count



&#x20;   active\_alarms



For running instances:



&#x20;   state == "running"



For stopped instances:



&#x20;   state == "stopped"



For active alarms:



&#x20;   state == "ALARM"



\---



\# 28. Overall Health Status



The current logic is:



&#x20;   "ALERT"

&#x20;       if active\_alarms > 0



&#x20;   otherwise:



&#x20;   "HEALTHY"



Therefore:



&#x20;   Active alarm > 0

&#x20;       |

&#x20;       v

&#x20;   ALERT



&#x20;   No active alarms

&#x20;       |

&#x20;       v

&#x20;   HEALTHY



IMPORTANT:



This is a basic health classification.



It does not mean that an environment with zero CloudWatch alarms is automatically completely secure or healthy.



Other findings such as public IP exposure, unusual CloudTrail activity, high CPU, missing monitoring, or service issues require additional analysis.



\---



\# 29. Health Summary Output



The function returns:



&#x20;   region



&#x20;   ec2

&#x20;       total\_instances

&#x20;       running

&#x20;       stopped

&#x20;       instances



&#x20;   cloudwatch

&#x20;       total\_alarms

&#x20;       active\_alarms

&#x20;       alarms



&#x20;   cloudtrail

&#x20;       lookback\_hours

&#x20;       event\_count

&#x20;       recent\_events



&#x20;   overall\_status



This structured response is passed to the AI agent for interpretation.



\---



\# 30. Tool 6 — get\_aws\_cost\_summary



Function:



&#x20;   get\_aws\_cost\_summary(days: int = 7)



Purpose:



Retrieves AWS cost information for a recent period.



Default:



&#x20;   7 days



Maximum:



&#x20;   30 days



The requested number of days is constrained using:



&#x20;   days = max(1, min(days, 30))



\---



\# 31. Cost Date Range



The server calculates:



&#x20;   end\_date = datetime.now(timezone.utc).date()



and:



&#x20;   start\_date = end\_date - timedelta(days=days)



The cost API therefore receives a date range.



\---



\# 32. AWS Cost Explorer API



The server calls:



&#x20;   ce.get\_cost\_and\_usage()



The configuration uses:



&#x20;   Granularity="DAILY"



and:



&#x20;   Metrics=\[

&#x20;       "UnblendedCost"

&#x20;   ]



The cost data is grouped by:



&#x20;   SERVICE



This allows the project to calculate cost by AWS service.



\---



\# 33. Cost Processing



The server calculates:



&#x20;   total\_cost



and:



&#x20;   daily\_cost



It also creates:



&#x20;   service\_totals



Service costs are accumulated and then sorted from highest to lowest.



The response returns the top:



&#x20;   10 services



\---



\# 34. Cost Output



The cost tool returns:



&#x20;   period\_days



&#x20;   start\_date



&#x20;   end\_date



&#x20;   currency



&#x20;   total\_cost\_usd



&#x20;   daily\_cost



&#x20;   top\_services



The currency is:



&#x20;   USD



\---



\# 35. Error Handling



All six tools use exception handling.



The basic pattern is:



&#x20;   try:

&#x20;       AWS operation

&#x20;   except Exception as error:

&#x20;       return error information



This prevents a single AWS API failure from automatically terminating the entire MCP server process.



\---



\# 36. Starting the MCP Server



At the bottom of the file:



&#x20;   if \_\_name\_\_ == "\_\_main\_\_":

&#x20;       mcp.run(transport="stdio")



The server uses:



&#x20;   stdio



transport.



This means the MCP server communicates through standard input/output rather than exposing a normal HTTP port.



\---



\# 37. Why the Server Appears to Hang



When we previously ran:



&#x20;   python mcp\_server.py



the process appeared to wait without showing a normal web server message.



This is expected for a stdio MCP server.



The server is waiting for an MCP client to communicate with it.



The normal architecture is:



&#x20;   MCP Client

&#x20;       |

&#x20;       | starts

&#x20;       v

&#x20;   mcp\_server.py

&#x20;       |

&#x20;       | stdio

&#x20;       v

&#x20;   MCP protocol messages



Therefore, the server should normally be started by the MCP client.



\---



\# 38. MCP Client Configuration



The main application uses a configuration conceptually similar to:



&#x20;   command = sys.executable



and:



&#x20;   args = \[

&#x20;       "-u",

&#x20;       "mcp\_server.py"

&#x20;   ]



The MCP client therefore starts the Python interpreter and launches:



&#x20;   mcp\_server.py



The `-u` option enables unbuffered output.



\---



\# 39. MCP Server Testing



The project used multiple tests.



Basic MCP server test:



&#x20;   python test\_mcp\_server.py



MCP client test:



&#x20;   python test\_mcp\_client.py



Real AWS MCP test:



&#x20;   python test\_real\_mcp.py



The real MCP test successfully discovered:



&#x20;   list\_ec2\_instances



&#x20;   get\_cloudwatch\_metrics



&#x20;   get\_cloudwatch\_alarms



&#x20;   get\_cloudtrail\_events



&#x20;   get\_aws\_health\_summary



&#x20;   get\_aws\_cost\_summary



This confirmed that the MCP server was exposing the AWS tools correctly.



\---



\# 40. MCP Development Debugging



During development, the project initially encountered an import error:



&#x20;   ModuleNotFoundError:

&#x20;   No module named 'mcp.server.mcpserver'



The MCP package was then inspected using:



&#x20;   python -m pip show mcp



The installed version was:



&#x20;   1.29.0



The implementation was subsequently updated to use:



&#x20;   from mcp.server.fastmcp import FastMCP



The final server successfully loaded the AWS tools.



\---



\# 41. Successful MCP Integration



The successful test produced:



&#x20;   TOOLS FOUND:



&#x20;   - list\_ec2\_instances

&#x20;   - get\_cloudwatch\_metrics

&#x20;   - get\_cloudwatch\_alarms

&#x20;   - get\_cloudtrail\_events

&#x20;   - get\_aws\_health\_summary

&#x20;   - get\_aws\_cost\_summary



This was an important milestone because it proved that:



&#x20;   Python

&#x20;      |

&#x20;      v

&#x20;   MCP Client

&#x20;      |

&#x20;      v

&#x20;   MCP Server

&#x20;      |

&#x20;      v

&#x20;   AWS Tools



was functioning correctly.



\---



\# 42. Complete MCP Architecture



The complete flow is:



&#x20;                   USER

&#x20;                     |

&#x20;                     v

&#x20;              LangChain Agent

&#x20;                     |

&#x20;                     v

&#x20;                Claude

&#x20;                     |

&#x20;               Tool decision

&#x20;                     |

&#x20;                     v

&#x20;               MCP Client

&#x20;                     |

&#x20;                 stdio

&#x20;                     |

&#x20;                     v

&#x20;               MCP Server

&#x20;                     |

&#x20;           +---------+---------+

&#x20;           |         |         |

&#x20;           v         v         v

&#x20;          EC2   CloudWatch  CloudTrail

&#x20;           |         |         |

&#x20;           +---------+---------+

&#x20;                     |

&#x20;                     v

&#x20;                AWS APIs

&#x20;                     |

&#x20;                     v

&#x20;              AWS ap-south-1



Cost analysis additionally uses:



&#x20;               MCP Server

&#x20;                    |

&#x20;                    v

&#x20;             Cost Explorer

&#x20;                    |

&#x20;                    v

&#x20;               us-east-1



\---



\# 43. Tool Summary



| MCP Tool | AWS Service | Purpose |

|---|---|---|

| list\_ec2\_instances | EC2 | List EC2 infrastructure |

| get\_cloudwatch\_metrics | CloudWatch | Retrieve EC2 CPU metrics |

| get\_cloudwatch\_alarms | CloudWatch | Retrieve alarms |

| get\_cloudtrail\_events | CloudTrail | Retrieve recent API activity |

| get\_aws\_health\_summary | EC2 + CloudWatch + CloudTrail | Consolidated health information |

| get\_aws\_cost\_summary | Cost Explorer | Retrieve recent AWS costs |



\---



\# 44. Security Model



The MCP server is designed for read-only infrastructure monitoring.



The server exposes inspection operations.



It does NOT expose functions for:



&#x20;   stop EC2



&#x20;   start EC2



&#x20;   terminate EC2



&#x20;   create EC2



&#x20;   modify security groups



&#x20;   modify IAM



&#x20;   delete resources



This is intentional.



The AI should observe and analyze infrastructure rather than directly making potentially destructive changes.



\---



\# 45. Important Design Principle



The MCP server should be treated as the controlled tool layer.



Claude should not directly execute:



&#x20;   boto3



or:



&#x20;   AWS CLI



Instead:



&#x20;   Claude

&#x20;      |

&#x20;      v

&#x20;   MCP Tool

&#x20;      |

&#x20;      v

&#x20;   Python function

&#x20;      |

&#x20;      v

&#x20;   boto3

&#x20;      |

&#x20;      v

&#x20;   AWS



This creates a clear separation between AI reasoning and infrastructure access.



\---



\# 46. What I Learned from mcp\_server.py



The most important concepts from this file are:



1\. FastMCP creates the MCP server.

2\. `@mcp.tool()` exposes Python functions as MCP tools.

3\. boto3 communicates with AWS.

4\. The AWS profile controls authentication.

5\. The AWS region controls where infrastructure APIs are queried.

6\. Each MCP tool performs a specific AWS operation.

7\. The tool returns structured Python dictionaries/lists.

8\. The AI consumes those structured results.

9\. The server uses stdio transport.

10\. The server is designed to be read-only.



\---



\# 47. Commands Related to MCP Server



Run the server:



&#x20;   python mcp\_server.py



Test the MCP server:



&#x20;   python test\_mcp\_server.py



Test MCP client:



&#x20;   python test\_mcp\_client.py



Test real AWS MCP:



&#x20;   python test\_real\_mcp.py



Check MCP package:



&#x20;   python -m pip show mcp



Check adapter package:



&#x20;   python -m pip show langchain-mcp-adapters



\---



\# 48. Final Concept



The most important thing to understand is:



MCP is NOT AWS.



MCP is the interface between the AI application and the tools.



In this project:



&#x20;   AWS

&#x20;     |

&#x20;     | boto3

&#x20;     v

&#x20;   MCP Server

&#x20;     |

&#x20;     | MCP protocol

&#x20;     v

&#x20;   MCP Client

&#x20;     |

&#x20;     v

&#x20;   LangChain Agent

&#x20;     |

&#x20;     v

&#x20;   Claude



The MCP server is therefore the bridge that turns AWS infrastructure operations into AI-accessible tools.

