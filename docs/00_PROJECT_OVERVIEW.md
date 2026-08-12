\# NeauraBuild AI DevOps — Project Overview



\## 1. Project Purpose



NeauraBuild AI DevOps is an AI-powered AWS infrastructure monitoring and analysis system.



The system allows a user to ask natural-language questions about AWS infrastructure, such as:



\- Show me all my EC2 instances

\- Check my CloudWatch alarms

\- Analyze recent CloudTrail activity

\- Perform a complete AWS health check

\- Show me my AWS cost summary



The system retrieves real AWS information through an AWS MCP server and uses an AI model to analyze the information and provide a DevOps-oriented response.



\---



\# 2. High-Level Architecture



User

&#x20; |

&#x20; v

Web Dashboard / CLI

&#x20; |

&#x20; v

FastAPI Backend

&#x20; |

&#x20; v

LangChain Agent

&#x20; |

&#x20; v

Claude Haiku 4.5

&#x20; |

&#x20; v

MCP Client

&#x20; |

&#x20; v

AWS MCP Server

&#x20; |

&#x20; +-------------------+

&#x20; |                   |

&#x20; v                   v

AWS APIs          AWS Services

&#x20;                     |

&#x20;       +-------------+-------------+

&#x20;       |             |             |

&#x20;      EC2       CloudWatch      CloudTrail

&#x20;       |             |             |

&#x20;       +-------------+-------------+

&#x20;                     |

&#x20;                     v

&#x20;                AWS ap-south-1

&#x20;                   Mumbai



\---



\# 3. AWS Region



The project is configured to work with:



Region:



ap-south-1



Location:



Asia Pacific (Mumbai)



AWS profile:



neaura-mcp



\---



\# 4. MCP Tools



The AWS MCP server currently exposes the following tools:



1\. list\_ec2\_instances

2\. get\_cloudwatch\_metrics

3\. get\_cloudwatch\_alarms

4\. get\_cloudtrail\_events

5\. get\_aws\_health\_summary

6\. get\_aws\_cost\_summary



These tools provide read-only AWS information to the AI agent.



\---



\# 5. Main Components



\## mcp\_server.py



The MCP server.



Its responsibility is to expose AWS functionality as MCP tools.



It connects Python functions to AWS APIs and makes those functions available to an AI agent.



\---



\## aws\_agent.py



The main AI DevOps agent.



Its responsibilities are:



\- Connect to the AWS MCP server

\- Load MCP tools

\- Connect to Claude

\- Create the LangChain agent

\- Accept user questions

\- Allow the AI to select appropriate AWS tools

\- Return a DevOps-oriented response



\---



\## backend/main.py



The FastAPI backend.



It provides HTTP endpoints that allow the web dashboard to communicate with the AI DevOps agent.



Main endpoints:



GET /api/health



POST /api/chat



\---



\## frontend/index.html



The web interface.



It provides:



\- AWS infrastructure dashboard

\- Infrastructure status cards

\- AI DevOps chat interface

\- Natural-language AWS queries



\---



\# 6. AWS Services Used



The project currently interacts with:



\- Amazon EC2

\- Amazon CloudWatch

\- AWS CloudTrail

\- AWS Health

\- AWS Cost Management



Amazon Bedrock was also investigated during development, but the current AI integration uses the Anthropic API with Claude Haiku 4.5.



\---



\# 7. Security Model



The AWS MCP integration is intended to operate with read-only permissions.



The AI agent must not:



\- Create AWS resources

\- Delete AWS resources

\- Modify AWS resources

\- Stop or start EC2 instances

\- Change security groups

\- Change IAM policies



The agent should only inspect infrastructure and provide recommendations.



\---



\# 8. Credentials



Sensitive credentials are stored locally and must never be committed to Git.



Examples:



\- AWS credentials

\- AWS access keys

\- Anthropic API key

\- .env file



The .gitignore file is used to prevent sensitive files from being committed.



\---



\# 9. Current Application Flow



Example question:



"Show me all my EC2 instances"



Flow:



1\. User enters the question.

2\. Web frontend or CLI receives the question.

3\. FastAPI or CLI passes the question to the LangChain agent.

4\. Claude analyzes the request.

5\. Claude determines that EC2 information is required.

6\. The MCP client communicates with the MCP server.

7\. The MCP server calls the AWS EC2 API.

8\. AWS returns the EC2 information.

9\. The result is provided back to Claude.

10\. Claude generates a human-readable DevOps response.

11\. The response is displayed to the user.



\---



\# 10. Example AWS Health Check



A complete AWS health check can analyze:



\- EC2 instances

\- CloudWatch alarms

\- CloudWatch metrics

\- CloudTrail activity

\- AWS Health events

\- AWS cost information



The AI then summarizes:



\- Overall health

\- Infrastructure findings

\- Security findings

\- Monitoring gaps

\- Cost observations

\- Recommendations



\---



\# 11. Technologies Used



Programming:



\- Python



AI:



\- Anthropic Claude Haiku 4.5

\- LangChain



AI Tool Protocol:



\- Model Context Protocol (MCP)



AWS:



\- EC2

\- CloudWatch

\- CloudTrail

\- AWS Health

\- AWS Cost Management



Backend:



\- FastAPI

\- Uvicorn



Frontend:



\- HTML

\- CSS

\- JavaScript



Version Control:



\- Git

\- GitHub



\---



\# 12. Important Design Principle



The project separates:



AI reasoning



from



AWS infrastructure access.



Claude does not directly receive AWS credentials.



Instead:



Claude

&#x20; |

&#x20; v

MCP Client

&#x20; |

&#x20; v

MCP Server

&#x20; |

&#x20; v

AWS APIs



This provides a controlled interface between the AI agent and AWS infrastructure.



\---



\# 13. Current Status



Completed:



\- AWS MCP server

\- AWS MCP tools

\- AWS read-only integration

\- MCP client testing

\- Claude API integration

\- LangChain agent

\- AWS health analysis

\- FastAPI backend

\- Web dashboard

\- Git version control



Current limitation:



The Anthropic API account/key currently reports insufficient API credit for additional Claude API requests.



The AWS MCP infrastructure and web/API architecture are functioning independently of this limitation.

