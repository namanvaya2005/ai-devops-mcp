\# Command Reference — AI DevOps MCP Project



\## 1. Project Location



Project directory:



&#x20;   C:\\Users\\NAMAN VAYA\\ai-devops-mcp





Navigate to the project:



&#x20;   cd C:\\Users\\NAMAN VAYA\\ai-devops-mcp





Verify current directory:



&#x20;   cd





\---



\# 2. Virtual Environment



\## Create virtual environment



&#x20;   python -m venv .venv





\## Activate virtual environment — Windows CMD



&#x20;   .venv\\Scripts\\activate





Expected prompt:



&#x20;   (.venv) C:\\Users\\NAMAN VAYA\\ai-devops-mcp>





\## Deactivate virtual environment



&#x20;   deactivate





\## Check Python executable



&#x20;   python -c "import sys; print(sys.executable)"





Expected path should contain:



&#x20;   .venv\\Scripts\\python.exe





\## Check Python version



&#x20;   python --version





\---



\# 3. Python Package Management



\## Upgrade pip



&#x20;   python -m pip install --upgrade pip





\## Install a package



&#x20;   python -m pip install <package-name>





\## Install project dependencies



&#x20;   python -m pip install -r requirements.txt





\## Check installed package



&#x20;   python -m pip show <package-name>





Examples:



&#x20;   python -m pip show mcp



&#x20;   python -m pip show fastapi



&#x20;   python -m pip show uvicorn



&#x20;   python -m pip show langchain



&#x20;   python -m pip show langchain-anthropic



&#x20;   python -m pip show langchain-mcp-adapters





\## List installed packages



&#x20;   python -m pip list





\## Generate requirements file



&#x20;   python -m pip freeze > requirements.txt





\---



\# 4. Environment Variables



\## Open .env



&#x20;   notepad .env





\## Open .env.example



&#x20;   notepad .env.example





\## Check whether Anthropic API key exists



&#x20;   python -c "from dotenv import load\_dotenv; import os; load\_dotenv(); print('Anthropic key configured:', bool(os.getenv('ANTHROPIC\_API\_KEY')))"





IMPORTANT:



Never print the actual API key.





\## Check AWS configuration



&#x20;   python -c "from dotenv import load\_dotenv; import os; load\_dotenv(); print('AWS profile:', os.getenv('AWS\_PROFILE')); print('AWS region:', os.getenv('AWS\_DEFAULT\_REGION'))"





Expected project configuration:



&#x20;   AWS profile:

&#x20;   neaura-mcp



&#x20;   AWS region:

&#x20;   ap-south-1





\---



\# 5. AWS CLI



\## Check AWS CLI



&#x20;   aws --version





\## Check AWS identity



&#x20;   aws sts get-caller-identity --profile neaura-mcp





This verifies which AWS identity is being used.





\## List configured AWS profiles



&#x20;   aws configure list-profiles





\## Check profile configuration



&#x20;   aws configure list --profile neaura-mcp





\## Check current AWS region



&#x20;   aws configure get region --profile neaura-mcp





\---



\# 6. AWS Region



Infrastructure region:



&#x20;   ap-south-1





Region name:



&#x20;   Asia Pacific (Mumbai)





AWS environment variable:



&#x20;   AWS\_DEFAULT\_REGION=ap-south-1





The MCP server uses:



&#x20;   AWS\_REGION = "ap-south-1"





\---



\# 7. AWS EC2 Commands



\## List EC2 instances



&#x20;   aws ec2 describe-instances --profile neaura-mcp --region ap-south-1





\## List only instance IDs



&#x20;   aws ec2 describe-instances ^

&#x20;     --query "Reservations\[].Instances\[].InstanceId" ^

&#x20;     --output table ^

&#x20;     --profile neaura-mcp ^

&#x20;     --region ap-south-1





\## Check running instances



&#x20;   aws ec2 describe-instances ^

&#x20;     --filters Name=instance-state-name,Values=running ^

&#x20;     --profile neaura-mcp ^

&#x20;     --region ap-south-1





The project itself normally retrieves EC2 information through:



&#x20;   boto3



inside:



&#x20;   mcp\_server.py





\---



\# 8. AWS CloudWatch Commands



\## List CloudWatch alarms



&#x20;   aws cloudwatch describe-alarms ^

&#x20;     --profile neaura-mcp ^

&#x20;     --region ap-south-1





\## List alarms currently in ALARM state



&#x20;   aws cloudwatch describe-alarms ^

&#x20;     --state-value ALARM ^

&#x20;     --profile neaura-mcp ^

&#x20;     --region ap-south-1





The project retrieves CloudWatch information through boto3.



The MCP tool is:



&#x20;   get\_cloudwatch\_alarms





\---



\# 9. AWS CloudTrail Commands



\## Lookup recent events



&#x20;   aws cloudtrail lookup-events ^

&#x20;     --max-results 20 ^

&#x20;     --profile neaura-mcp ^

&#x20;     --region ap-south-1





The project exposes this through:



&#x20;   get\_cloudtrail\_events





The MCP server limits:



&#x20;   Lookback:

&#x20;       maximum 24 hours



&#x20;   Events:

&#x20;       maximum 50





\---



\# 10. AWS Cost Explorer



Cost Explorer uses:



&#x20;   us-east-1





inside the MCP server.



The MCP tool is:



&#x20;   get\_aws\_cost\_summary





The tool supports:



&#x20;   1 to 30 days





Example question:



&#x20;   Show me my AWS costs for the last 7 days.





\---



\# 11. MCP Server



\## Run MCP server directly



&#x20;   python mcp\_server.py





IMPORTANT:



The MCP server uses:



&#x20;   stdio



transport.



Therefore, when run directly, it may appear to simply wait.



This is expected because it is designed to communicate with an MCP client.





\---



\# 12. MCP Server Tools



The project exposes six tools:



&#x20;   list\_ec2\_instances



&#x20;   get\_cloudwatch\_metrics



&#x20;   get\_cloudwatch\_alarms



&#x20;   get\_cloudtrail\_events



&#x20;   get\_aws\_health\_summary



&#x20;   get\_aws\_cost\_summary





\---



\# 13. MCP Package Checks



Check MCP installation:



&#x20;   python -m pip show mcp





Check MCP version:



&#x20;   python -c "import mcp; print(mcp.\_\_version\_\_)"





Check LangChain MCP adapter:



&#x20;   python -m pip show langchain-mcp-adapters





\---



\# 14. MCP Server Test



Run:



&#x20;   python test\_mcp\_server.py





Purpose:



Tests whether the MCP server itself can initialize and expose MCP functionality.





\---



\# 15. MCP Client Test



Run:



&#x20;   python test\_mcp\_client.py





Purpose:



Tests basic MCP client/server communication.





\---



\# 16. Real AWS MCP Test



Run:



&#x20;   python test\_real\_mcp.py





Purpose:



Tests the actual AWS MCP server and verifies that the AWS tools can be discovered.





Expected tools:



&#x20;   list\_ec2\_instances



&#x20;   get\_cloudwatch\_metrics



&#x20;   get\_cloudwatch\_alarms



&#x20;   get\_cloudtrail\_events



&#x20;   get\_aws\_health\_summary



&#x20;   get\_aws\_cost\_summary





\---



\# 17. Claude Test



Run:



&#x20;   python test\_claude.py





Purpose:



Tests Anthropic/Claude independently from MCP and AWS.





This is useful when debugging:



&#x20;   Anthropic API

&#x20;   Model availability

&#x20;   API authentication

&#x20;   API credits





\---



\# 18. Bedrock Test



Run:



&#x20;   python test\_bedrock.py





Purpose:



Tests the Amazon Bedrock integration.





The project previously encountered:



&#x20;   ThrottlingException



&#x20;   Too many tokens per day,

&#x20;   please wait before trying again.





Because of this, Anthropic API was used for the AI inference layer.





\---



\# 19. AWS Test



Run:



&#x20;   python test\_aws.py





Purpose:



Tests direct AWS access and boto3/AWS configuration.





\---



\# 20. Full AI Agent



Run:



&#x20;   python aws\_agent.py





This starts the complete CLI AI DevOps agent.



Architecture:



&#x20;   User

&#x20;     |

&#x20;     v

&#x20;   aws\_agent.py

&#x20;     |

&#x20;     v

&#x20;   Claude

&#x20;     |

&#x20;     v

&#x20;   MCP Client

&#x20;     |

&#x20;     v

&#x20;   MCP Server

&#x20;     |

&#x20;     v

&#x20;   AWS





\---



\# 21. Interactive Agent



The interactive agent allows questions such as:



&#x20;   You: show me all my ec2 instances





&#x20;   You: check CPU utilization





&#x20;   You: show me CloudWatch alarms





&#x20;   You: show recent CloudTrail activity





&#x20;   You: show AWS costs





&#x20;   You: perform a complete AWS health check





To stop:



&#x20;   exit





\---



\# 22. FastAPI



\## Start FastAPI



&#x20;   python -m uvicorn backend.main:app --reload





Backend address:



&#x20;   http://127.0.0.1:8000





\---



\# 23. FastAPI Swagger



Open:



&#x20;   http://127.0.0.1:8000/docs





Swagger provides interactive API testing.





\---



\# 24. OpenAPI



Open:



&#x20;   http://127.0.0.1:8000/openapi.json





This displays the generated OpenAPI specification.





\---



\# 25. FastAPI Health Endpoint



Open:



&#x20;   http://127.0.0.1:8000/api/health





Or use:



&#x20;   curl http://127.0.0.1:8000/api/health





Purpose:



Checks whether the backend is running.





\---



\# 26. FastAPI Chat Endpoint



Endpoint:



&#x20;   POST /api/chat





Purpose:



Accepts an AWS/DevOps question and sends it through the AI agent.





Example question:



&#x20;   show me all my EC2 instances





The frontend communicates with:



&#x20;   /api/chat





\---



\# 27. curl Chat Test



A Windows CMD example:



&#x20;   curl -X POST http://127.0.0.1:8000/api/chat ^

&#x20;     -H "Content-Type: application/json" ^

&#x20;     -d "{\\"message\\":\\"show me all my EC2 instances\\"}"





IMPORTANT:



The exact request field must match the request model implemented in:



&#x20;   backend/main.py





\---



\# 28. Open Backend File



&#x20;   notepad backend\\main.py





\---



\# 29. Open Frontend



The frontend location depends on the project's current frontend structure.



To inspect the project:



&#x20;   dir





To inspect subdirectories:



&#x20;   dir /AD





\---



\# 30. Open Main Agent



&#x20;   notepad aws\_agent.py





\---



\# 31. Open MCP Server



&#x20;   notepad mcp\_server.py





\---



\# 32. Open Claude Test



&#x20;   notepad test\_claude.py





\---



\# 33. Open MCP Client Test



&#x20;   notepad test\_mcp\_client.py





\---



\# 34. Open Real MCP Test



&#x20;   notepad test\_real\_mcp.py





\---



\# 35. Open Documentation



Open AWS setup:



&#x20;   notepad docs\\01\_AWS\_SETUP.md





Open MCP server:



&#x20;   notepad docs\\02\_MCP\_SERVER.md





Open MCP client:



&#x20;   notepad docs\\03\_MCP\_CLIENT.md





Open Claude/LangChain:



&#x20;   notepad docs\\04\_CLAUDE\_LANGCHAIN.md





Open AWS agent:



&#x20;   notepad docs\\05\_AWS\_AGENT.md





Open FastAPI:



&#x20;   notepad docs\\06\_FASTAPI\_BACKEND.md





Open frontend:



&#x20;   notepad docs\\07\_FRONTEND.md





Open GitHub documentation:



&#x20;   notepad docs\\08\_GITHUB\_DEPLOYMENT.md





Open command reference:



&#x20;   notepad docs\\09\_COMMAND\_REFERENCE.md





\---



\# 36. Windows File Commands



\## Show files



&#x20;   dir





\## Show directories



&#x20;   dir /AD





\## Change directory



&#x20;   cd <directory>





\## Go back one directory



&#x20;   cd ..





\## Open file in Notepad



&#x20;   notepad <filename>





\## Create a directory



&#x20;   mkdir <directory>





Example:



&#x20;   mkdir docs





\---



\# 37. Git Initialization



Check Git:



&#x20;   git --version





Initialize repository:



&#x20;   git init





Check status:



&#x20;   git status





\---



\# 38. Git Staging



Stage one file:



&#x20;   git add <filename>





Stage everything:



&#x20;   git add .





Remove a staged file:



&#x20;   git restore --staged <filename>





Check staged files:



&#x20;   git status





\---



\# 39. Git Commit



Create commit:



&#x20;   git commit -m "Description"





Initial project commit:



&#x20;   git commit -m "Initial AI DevOps MCP agent"





Example feature commit:



&#x20;   git commit -m "Add AI DevOps intelligence"





\---



\# 40. Git Branches



List branches:



&#x20;   git branch





Create and switch to a feature branch:



&#x20;   git checkout -b feature/devops-intelligence





Switch branch:



&#x20;   git checkout master





or:



&#x20;   git checkout main





Rename current branch:



&#x20;   git branch -M main





\---



\# 41. Git History



Show commits:



&#x20;   git log





Compact history:



&#x20;   git log --oneline





Show recent commits:



&#x20;   git log --oneline -5





\---



\# 42. Git Diff



Show unstaged changes:



&#x20;   git diff





Show staged changes:



&#x20;   git diff --cached





\---



\# 43. Git Remote



Show configured remotes:



&#x20;   git remote -v





Add GitHub remote:



&#x20;   git remote add origin <repository-url>





Remove remote:



&#x20;   git remote remove origin





\---



\# 44. GitHub Push



Push main branch:



&#x20;   git push -u origin main





Push feature branch:



&#x20;   git push -u origin feature/devops-intelligence





After upstream is configured:



&#x20;   git push





\---



\# 45. GitHub Pull



Pull latest changes:



&#x20;   git pull





Pull a specific branch:



&#x20;   git pull origin main





\---



\# 46. Git Clone



Clone repository:



&#x20;   git clone <repository-url>





Enter repository:



&#x20;   cd <repository-name>





\---



\# 47. Git Status Workflow



Before making changes:



&#x20;   git status





After changing files:



&#x20;   git status





Before staging:



&#x20;   git diff





Stage:



&#x20;   git add .





Review staged changes:



&#x20;   git diff --cached





Commit:



&#x20;   git commit -m "Description"





Verify:



&#x20;   git status





Expected:



&#x20;   nothing to commit,

&#x20;   working tree clean





\---



\# 48. Secret Search



Search Python and JSON files:



&#x20;   findstr /S /I /N "AKIA ASIA sk-ant password secret token access\_key" \*.py \*.json





This searches for common credential/secret patterns.



IMPORTANT:



This is only a basic text search.



It does not guarantee that the repository contains no secrets.





\---



\# 49. Check .gitignore



Open:



&#x20;   notepad .gitignore





Important entries should include appropriate exclusions for:



&#x20;   .env



&#x20;   .venv/



&#x20;   \_\_pycache\_\_/



&#x20;   \*.pyc





The exact `.gitignore` should be reviewed before pushing publicly.





\---



\# 50. Requirements



Generate requirements:



&#x20;   python -m pip freeze > requirements.txt





Install:



&#x20;   python -m pip install -r requirements.txt





Open:



&#x20;   notepad requirements.txt





\---



\# 51. Python-dotenv



Install:



&#x20;   python -m pip install python-dotenv





Purpose:



Loads environment variables from:



&#x20;   .env





\---



\# 52. FastAPI Installation



Install:



&#x20;   python -m pip install fastapi uvicorn





Run:



&#x20;   python -m uvicorn backend.main:app --reload





\---



\# 53. Core Packages



Important project packages include:



&#x20;   mcp



&#x20;   boto3



&#x20;   anthropic



&#x20;   langchain



&#x20;   langchain-anthropic



&#x20;   langchain-mcp-adapters



&#x20;   fastapi



&#x20;   uvicorn



&#x20;   python-dotenv





The exact installed versions are recorded in:



&#x20;   requirements.txt





\---



\# 54. Development Environment Verification



Run:



&#x20;   python --version





Then:



&#x20;   python -c "import sys; print(sys.executable)"





Then:



&#x20;   python -m pip list





Then:



&#x20;   python -m pip show mcp





Then:



&#x20;   python -m pip show langchain-anthropic





Then:



&#x20;   python -m pip show langchain-mcp-adapters





This verifies the basic Python environment.





\---



\# 55. Recommended Test Sequence



When starting the project from scratch:



&#x20;   1. Activate environment.



&#x20;       .venv\\Scripts\\activate





&#x20;   2. Verify Python.



&#x20;       python -c "import sys; print(sys.executable)"





&#x20;   3. Verify AWS.



&#x20;       aws sts get-caller-identity --profile neaura-mcp





&#x20;   4. Test AWS.



&#x20;       python test\_aws.py





&#x20;   5. Test MCP server.



&#x20;       python test\_mcp\_server.py





&#x20;   6. Test MCP client.



&#x20;       python test\_mcp\_client.py





&#x20;   7. Test real AWS MCP.



&#x20;       python test\_real\_mcp.py





&#x20;   8. Test Claude.



&#x20;       python test\_claude.py





&#x20;   9. Run complete agent.



&#x20;       python aws\_agent.py





&#x20;   10. Start FastAPI.



&#x20;       python -m uvicorn backend.main:app --reload





&#x20;   11. Open Swagger.



&#x20;       http://127.0.0.1:8000/docs





&#x20;   12. Test frontend.





\---



\# 56. Troubleshooting Commands



\## Check Python location



&#x20;   where python





\## Check pip location



&#x20;   where pip





\## Check AWS CLI



&#x20;   aws --version





\## Check Git



&#x20;   git --version





\## Check MCP



&#x20;   python -m pip show mcp





\## Check FastAPI



&#x20;   python -m pip show fastapi





\## Check Uvicorn



&#x20;   python -m pip show uvicorn





\## Check Anthropic



&#x20;   python -m pip show anthropic





\---



\# 57. Common Errors



\## Error



&#x20;   'ollama' is not recognized as an internal or external command



Meaning:



&#x20;   Ollama is not installed or not available in PATH.



Ollama was investigated as an alternative local model but was not used in the final architecture.





\---



\## Error



&#x20;   fatal: not a git repository



Meaning:



&#x20;   Git had not yet been initialized in the current directory.



Solution:



&#x20;   git init





\---



\## Error



&#x20;   Anthropic authentication failed



Meaning:



&#x20;   ANTHROPIC\_API\_KEY was not available to the process.



Check:



&#x20;   .env



and:



&#x20;   python-dotenv





\---



\## Error



&#x20;   model: claude-3-5-haiku-latest



Meaning:



&#x20;   The requested Anthropic model identifier was unavailable for the API configuration.



The project subsequently used:



&#x20;   claude-haiku-4-5





\---



\## Error



&#x20;   Your credit balance is too low to access the Anthropic API



Meaning:



&#x20;   The Anthropic API account does not currently have enough available credit for the request.





\---



\## Error



&#x20;   ThrottlingException



&#x20;   Too many tokens per day,

&#x20;   please wait before trying again.



Meaning:



&#x20;   Amazon Bedrock inference was being throttled because of the available token/request quota.





\---



\## Error



&#x20;   Connection closed



Meaning:



&#x20;   MCP client/server communication failed or the MCP subprocess terminated unexpectedly.



Troubleshoot:



&#x20;   python test\_mcp\_server.py



&#x20;   python test\_mcp\_client.py



&#x20;   python test\_real\_mcp.py





\---



\## Error



&#x20;   ModuleNotFoundError:

&#x20;   No module named 'mcp.server.mcpserver'



Meaning:



&#x20;   The MCP server code was using an incompatible import path.



The project moved to:



&#x20;   from mcp.server.fastmcp import FastMCP





\---



\## Error



&#x20;   system cannot identify path specified



Meaning:



&#x20;   Windows could not find the specified file or directory.



Check:



&#x20;   cd



&#x20;   dir



&#x20;   dir /AD





Then verify the intended path exists.





\---



\# 58. Important Development Rule



Do not debug the entire system at once.



Use the layered approach:



&#x20;   Python

&#x20;     ↓

&#x20;   AWS

&#x20;     ↓

&#x20;   MCP Server

&#x20;     ↓

&#x20;   MCP Client

&#x20;     ↓

&#x20;   Claude

&#x20;     ↓

&#x20;   LangChain Agent

&#x20;     ↓

&#x20;   FastAPI

&#x20;     ↓

&#x20;   Frontend





Test each layer independently.





\---



\# 59. Complete Architecture Command Map



&#x20;   AWS:



&#x20;       aws sts get-caller-identity

&#x20;       aws ec2 describe-instances

&#x20;       aws cloudwatch describe-alarms

&#x20;       aws cloudtrail lookup-events





&#x20;   MCP:



&#x20;       python mcp\_server.py

&#x20;       python test\_mcp\_server.py

&#x20;       python test\_mcp\_client.py

&#x20;       python test\_real\_mcp.py





&#x20;   Claude:



&#x20;       python test\_claude.py





&#x20;   Agent:



&#x20;       python aws\_agent.py





&#x20;   FastAPI:



&#x20;       python -m uvicorn backend.main:app --reload





&#x20;   Git:



&#x20;       git status

&#x20;       git add .

&#x20;       git commit

&#x20;       git branch

&#x20;       git log

&#x20;       git remote -v

&#x20;       git push





\---



\# 60. Complete Project Startup



The simplest complete startup sequence is:



&#x20;   cd C:\\Users\\NAMAN VAYA\\ai-devops-mcp



&#x20;   .venv\\Scripts\\activate



&#x20;   python -c "import sys; print(sys.executable)"



&#x20;   aws sts get-caller-identity --profile neaura-mcp



&#x20;   python test\_real\_mcp.py



&#x20;   python test\_claude.py



&#x20;   python aws\_agent.py





For web application:



&#x20;   python -m uvicorn backend.main:app --reload





Then open:



&#x20;   http://127.0.0.1:8000/docs





\---



\# 61. Complete Git Workflow



&#x20;   cd C:\\Users\\NAMAN VAYA\\ai-devops-mcp



&#x20;   .venv\\Scripts\\activate



&#x20;   git status



&#x20;   git diff



&#x20;   git add .



&#x20;   git status



&#x20;   git diff --cached



&#x20;   git commit -m "Description"



&#x20;   git status



&#x20;   git push





\---



\# 62. Most Frequently Used Commands



These are the commands most likely to be used during normal development:



&#x20;   .venv\\Scripts\\activate



&#x20;   python aws\_agent.py



&#x20;   python test\_real\_mcp.py



&#x20;   python test\_claude.py



&#x20;   python -m uvicorn backend.main:app --reload



&#x20;   git status



&#x20;   git add .



&#x20;   git commit -m "Description"



&#x20;   git push





\---



\# 63. One-Page Cheat Sheet



\## Environment



&#x20;   cd C:\\Users\\NAMAN VAYA\\ai-devops-mcp



&#x20;   .venv\\Scripts\\activate



&#x20;   python --version



&#x20;   python -c "import sys; print(sys.executable)"





\## AWS



&#x20;   aws sts get-caller-identity --profile neaura-mcp



&#x20;   aws ec2 describe-instances --profile neaura-mcp --region ap-south-1





\## MCP



&#x20;   python test\_mcp\_server.py



&#x20;   python test\_mcp\_client.py



&#x20;   python test\_real\_mcp.py





\## Claude



&#x20;   python test\_claude.py





\## Agent



&#x20;   python aws\_agent.py





\## FastAPI



&#x20;   python -m uvicorn backend.main:app --reload





\## Browser



&#x20;   http://127.0.0.1:8000/docs



&#x20;   http://127.0.0.1:8000/api/health





\## Git



&#x20;   git status



&#x20;   git add .



&#x20;   git commit -m "Description"



&#x20;   git branch



&#x20;   git log --oneline



&#x20;   git remote -v



&#x20;   git push





\---



\# 64. Final Command Flow



The entire development command flow can be visualized as:



&#x20;                      PROJECT

&#x20;                         |

&#x20;                         v

&#x20;                   cd project

&#x20;                         |

&#x20;                         v

&#x20;                activate .venv

&#x20;                         |

&#x20;                         v

&#x20;                 verify Python

&#x20;                         |

&#x20;                         v

&#x20;                 verify AWS CLI

&#x20;                         |

&#x20;                         v

&#x20;                 test AWS access

&#x20;                         |

&#x20;                         v

&#x20;                 test MCP server

&#x20;                         |

&#x20;                         v

&#x20;                 test MCP client

&#x20;                         |

&#x20;                         v

&#x20;                 test real AWS MCP

&#x20;                         |

&#x20;                         v

&#x20;                   test Claude

&#x20;                         |

&#x20;                         v

&#x20;                   run AI agent

&#x20;                         |

&#x20;                         v

&#x20;                 start FastAPI

&#x20;                         |

&#x20;                         v

&#x20;                   test Swagger

&#x20;                         |

&#x20;                         v

&#x20;                   test frontend

&#x20;                         |

&#x20;                         v

&#x20;                   git status

&#x20;                         |

&#x20;                         v

&#x20;                     git add

&#x20;                         |

&#x20;                         v

&#x20;                    git commit

&#x20;                         |

&#x20;                         v

&#x20;                     git push

&#x20;                         |

&#x20;                         v

&#x20;                      GitHub





\---



\# 65. Final Principle



The commands in this document are grouped by layer:



&#x20;   Python

&#x20;      ↓

&#x20;   AWS

&#x20;      ↓

&#x20;   MCP

&#x20;      ↓

&#x20;   Claude

&#x20;      ↓

&#x20;   LangChain Agent

&#x20;      ↓

&#x20;   FastAPI

&#x20;      ↓

&#x20;   Frontend

&#x20;      ↓

&#x20;   Git/GitHub





When troubleshooting, identify the layer first.



Then run the commands relevant to that layer.



This prevents unnecessary changes and makes debugging systematic.

