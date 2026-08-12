\# Frontend — AI DevOps Web Interface



\## 1. Purpose



The frontend is the user-facing layer of the NeauraBuild AI DevOps project.



It provides a web interface where a user can enter a natural-language AWS/DevOps question.



Example:



&#x20;   Show me all my EC2 instances



The frontend sends the question to the FastAPI backend.



The backend then handles:



&#x20;   LangChain

&#x20;       ↓

&#x20;   Claude

&#x20;       ↓

&#x20;   MCP

&#x20;       ↓

&#x20;   AWS



The final AI response is returned to the frontend and displayed to the user.



\---



\# 2. Frontend Architecture



The frontend is positioned above the FastAPI backend.



The architecture is:



&#x20;   User

&#x20;     |

&#x20;     v

&#x20;   Web Browser

&#x20;     |

&#x20;     v

&#x20;   Frontend UI

&#x20;     |

&#x20;     | HTTP POST

&#x20;     v

&#x20;   FastAPI

&#x20;     |

&#x20;     v

&#x20;   LangChain Agent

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

&#x20;     |

&#x20;     v

&#x20;   AWS Data

&#x20;     |

&#x20;     v

&#x20;   Claude

&#x20;     |

&#x20;     v

&#x20;   FastAPI

&#x20;     |

&#x20;     v

&#x20;   Frontend

&#x20;     |

&#x20;     v

&#x20;   User



\---



\# 3. Role of the Frontend



The frontend is responsible for:



\- Displaying the AI DevOps interface.

\- Accepting the user's question.

\- Sending the question to the backend.

\- Waiting for the AI response.

\- Displaying the result.

\- Showing loading/error states.

\- Providing a simple interface for AWS infrastructure analysis.



The frontend does NOT directly communicate with AWS.



\---



\# 4. Important Security Principle



The frontend must never contain AWS credentials.



It must also never contain the Anthropic API key.



The frontend only sends the user's question to the backend.



Correct:



&#x20;   Browser

&#x20;      |

&#x20;      | User question

&#x20;      v

&#x20;   FastAPI

&#x20;      |

&#x20;      v

&#x20;   Anthropic

&#x20;      |

&#x20;      v

&#x20;   MCP

&#x20;      |

&#x20;      v

&#x20;   AWS



Incorrect:



&#x20;   Browser

&#x20;      |

&#x20;      +---- AWS credentials

&#x20;      |

&#x20;      +---- Anthropic API key

&#x20;      |

&#x20;      v

&#x20;   AWS



\---



\# 5. Frontend-to-Backend Communication



The primary communication mechanism is HTTP.



The frontend sends a request to:



&#x20;   POST /api/chat



The backend processes the request and returns the AI response.



Conceptually:



&#x20;   Frontend

&#x20;      |

&#x20;      | POST /api/chat

&#x20;      |

&#x20;      | {

&#x20;      |   "message": "show me all my EC2 instances"

&#x20;      | }

&#x20;      |

&#x20;      v

&#x20;   FastAPI

&#x20;      |

&#x20;      v

&#x20;   AI Agent

&#x20;      |

&#x20;      v

&#x20;   Response

&#x20;      |

&#x20;      v

&#x20;   Frontend



\---



\# 6. User Input



The main user interaction is the AWS/DevOps question.



Examples:



&#x20;   Show me all my EC2 instances.



&#x20;   Check CPU utilization.



&#x20;   Show me CloudWatch alarms.



&#x20;   Show recent CloudTrail activity.



&#x20;   Check my AWS costs.



&#x20;   Perform a complete AWS health check.



The frontend does not need separate forms for every AWS service.



Natural language is used as the interface.



\---



\# 7. Natural-Language Interface



The project is designed around natural-language interaction.



Traditional monitoring:



&#x20;   User

&#x20;     ↓

&#x20;   Open EC2

&#x20;     ↓

&#x20;   Find instance

&#x20;     ↓

&#x20;   Open CloudWatch

&#x20;     ↓

&#x20;   Find CPU metric

&#x20;     ↓

&#x20;   Analyze data manually



AI DevOps interface:



&#x20;   User

&#x20;     ↓

&#x20;   "Check the health of my AWS environment"

&#x20;     ↓

&#x20;   AI

&#x20;     ↓

&#x20;   AWS analysis



This is one of the main advantages of the project.



\---



\# 8. Chat Request



When the user submits a question, the frontend sends it to:



&#x20;   /api/chat



The request conceptually contains:



&#x20;   {

&#x20;       "message": "show me all my EC2 instances"

&#x20;   }



The exact request schema is defined by the FastAPI backend.



The frontend should always follow the backend's request schema.



\---



\# 9. Chat Response



The backend returns the AI-generated result.



Conceptually:



&#x20;   {

&#x20;       "response": "Here are your EC2 instances..."

&#x20;   }



The frontend then extracts the response and displays it.



The exact response structure depends on the implementation of:



&#x20;   backend/main.py



\---



\# 10. Request Lifecycle



The complete frontend request lifecycle is:



&#x20;   1. User enters a question.



&#x20;   2. User clicks Send.



&#x20;   3. Frontend validates the input.



&#x20;   4. Frontend displays a loading state.



&#x20;   5. Frontend sends POST /api/chat.



&#x20;   6. FastAPI receives the request.



&#x20;   7. FastAPI invokes the AI agent.



&#x20;   8. Claude determines the required MCP tool.



&#x20;   9. MCP server retrieves AWS information.



&#x20;   10. Claude analyzes the information.



&#x20;   11. FastAPI returns the response.



&#x20;   12. Frontend receives the response.



&#x20;   13. Loading state is removed.



&#x20;   14. AI response is displayed.



\---



\# 11. Frontend Flowchart



&#x20;   ┌────────────────────────┐

&#x20;   │         USER           │

&#x20;   │                        │

&#x20;   │ AWS/DevOps question    │

&#x20;   └───────────┬────────────┘

&#x20;               |

&#x20;               v

&#x20;   ┌────────────────────────┐

&#x20;   │       FRONTEND         │

&#x20;   │                        │

&#x20;   │ Input + Send           │

&#x20;   └───────────┬────────────┘

&#x20;               |

&#x20;               | POST /api/chat

&#x20;               v

&#x20;   ┌────────────────────────┐

&#x20;   │       FASTAPI          │

&#x20;   └───────────┬────────────┘

&#x20;               |

&#x20;               v

&#x20;   ┌────────────────────────┐

&#x20;   │     LANGCHAIN AGENT    │

&#x20;   └───────────┬────────────┘

&#x20;               |

&#x20;               v

&#x20;   ┌────────────────────────┐

&#x20;   │        CLAUDE          │

&#x20;   └───────────┬────────────┘

&#x20;               |

&#x20;               v

&#x20;   ┌────────────────────────┐

&#x20;   │       MCP SERVER       │

&#x20;   └───────────┬────────────┘

&#x20;               |

&#x20;               v

&#x20;   ┌────────────────────────┐

&#x20;   │          AWS           │

&#x20;   └───────────┬────────────┘

&#x20;               |

&#x20;               v

&#x20;        AWS information

&#x20;               |

&#x20;               v

&#x20;            Claude

&#x20;               |

&#x20;               v

&#x20;            FastAPI

&#x20;               |

&#x20;               v

&#x20;          FRONTEND

&#x20;               |

&#x20;               v

&#x20;             USER



\---



\# 12. Loading State



While the backend is processing the request, the frontend should show that the AI is working.



Example:



&#x20;   Analyzing AWS infrastructure...



or:



&#x20;   AI is analyzing...



This is important because the request may require:



&#x20;   Claude API

&#x20;      +

&#x20;   MCP

&#x20;      +

&#x20;   AWS API calls



and therefore may not return instantly.



\---



\# 13. Error Handling



The frontend should handle at least three types of failures.



\## Backend unavailable



Example:



&#x20;   Failed to fetch



Possible cause:



&#x20;   FastAPI server is not running.



Check:



&#x20;   python -m uvicorn backend.main:app --reload



\---



\## AI provider error



Example:



&#x20;   Anthropic credit balance is too low.



The backend should return a meaningful error message.



The frontend should display it rather than appearing frozen.



\---



\## AWS/MCP error



Example:



&#x20;   AWS authentication error



or:



&#x20;   MCP connection error



The frontend should show that the backend could not complete the AWS analysis.



\---



\# 14. Anthropic Credit Error Encountered



During development, the frontend/backend request successfully reached the backend and MCP tools were successfully loaded.



The logs showed:



&#x20;   MCP tools loaded:



&#x20;   - list\_ec2\_instances

&#x20;   - get\_cloudwatch\_metrics

&#x20;   - get\_cloudwatch\_alarms

&#x20;   - get\_cloudtrail\_events

&#x20;   - get\_aws\_health\_summary

&#x20;   - get\_aws\_cost\_summary



The request then failed at the Anthropic layer with:



&#x20;   BadRequestError



&#x20;   Your credit balance is too low to access the Anthropic API.



This confirms that the frontend was able to communicate with the backend.



The failure occurred when the backend attempted to use Claude.



\---



\# 15. Backend Health Check



The frontend/backend architecture also has:



&#x20;   GET /api/health



This endpoint can be used to check whether the backend is running.



The local URL is:



&#x20;   http://127.0.0.1:8000/api/health



If the backend is working, it should return its health information.



\---



\# 16. FastAPI Swagger



FastAPI automatically provides:



&#x20;   http://127.0.0.1:8000/docs



This is useful for testing the backend independently of the frontend.



The recommended debugging order is:



&#x20;   Frontend problem?

&#x20;         |

&#x20;         v

&#x20;   Test /docs

&#x20;         |

&#x20;         v

&#x20;   Test /api/health

&#x20;         |

&#x20;         v

&#x20;   Test /api/chat

&#x20;         |

&#x20;         v

&#x20;   Test AI

&#x20;         |

&#x20;         v

&#x20;   Test MCP

&#x20;         |

&#x20;         v

&#x20;   Test AWS



\---



\# 17. Frontend Debugging



If the frontend does not work:



\## Step 1



Check whether FastAPI is running.



Command:



&#x20;   python -m uvicorn backend.main:app --reload



\---



\## Step 2



Open:



&#x20;   http://127.0.0.1:8000/docs



\---



\## Step 3



Test:



&#x20;   GET /api/health



\---



\## Step 4



Test:



&#x20;   POST /api/chat



\---



\## Step 5



Check the terminal running FastAPI.



Look for:



&#x20;   POST /api/chat



and any errors.



\---



\# 18. Browser Developer Tools



Browser developer tools can be used to inspect frontend/backend communication.



Useful browser tools include:



&#x20;   Console

&#x20;   Network

&#x20;   Application



The Network tab can show:



&#x20;   Request URL

&#x20;   Request method

&#x20;   Request payload

&#x20;   Response

&#x20;   HTTP status



For example:



&#x20;   POST

&#x20;   /api/chat



\---



\# 19. Network Debugging



A successful request should look conceptually like:



&#x20;   Browser

&#x20;      |

&#x20;      | POST /api/chat

&#x20;      |

&#x20;      v

&#x20;   127.0.0.1:8000

&#x20;      |

&#x20;      v

&#x20;   Response



If the request never reaches FastAPI:



&#x20;   Browser/frontend problem



If the request reaches FastAPI but fails:



&#x20;   Backend/AI/MCP/AWS problem



This separation makes debugging easier.



\---



\# 20. CORS



If the frontend and backend run on different ports, they may have different origins.



Example:



&#x20;   Frontend:



&#x20;   http://127.0.0.1:5500



&#x20;   Backend:



&#x20;   http://127.0.0.1:8000



The browser may therefore require CORS configuration.



FastAPI can use CORS middleware when necessary.



For development, the backend may allow the frontend origin.



For production, only trusted origins should be allowed.



\---



\# 21. Frontend Does Not Need AWS SDK



The frontend does not need:



&#x20;   boto3



&#x20;   AWS CLI



&#x20;   AWS credentials



&#x20;   AWS SDK



The frontend only needs to communicate with:



&#x20;   FastAPI



This keeps the architecture clean.



\---



\# 22. Frontend Does Not Need MCP



The browser does not need to implement the MCP protocol.



MCP remains inside the backend architecture.



Correct:



&#x20;   Browser

&#x20;      |

&#x20;      v

&#x20;   FastAPI

&#x20;      |

&#x20;      v

&#x20;   MCP Client

&#x20;      |

&#x20;      v

&#x20;   MCP Server



This prevents infrastructure logic from being exposed to the client.



\---



\# 23. Frontend Does Not Need Claude API Key



The browser should never call:



&#x20;   Anthropic API



directly.



Correct:



&#x20;   Browser

&#x20;      |

&#x20;      v

&#x20;   FastAPI

&#x20;      |

&#x20;      v

&#x20;   Anthropic





This prevents the API key from being exposed to users.



\---



\# 24. UI Concept



The intended interface is an AWS-focused AI DevOps dashboard.



The main interface can contain:



&#x20;   ┌─────────────────────────────────────────┐

&#x20;   │       AWS AI DEVOPS ASSISTANT           │

&#x20;   ├─────────────────────────────────────────┤

&#x20;   │                                         │

&#x20;   │  Ask anything about your AWS setup      │

&#x20;   │                                         │

&#x20;   │  ┌───────────────────────────────────┐  │

&#x20;   │  │ Show me all my EC2 instances      │  │

&#x20;   │  └───────────────────────────────────┘  │

&#x20;   │                                         │

&#x20;   │                 \[ Analyze ]             │

&#x20;   │                                         │

&#x20;   ├─────────────────────────────────────────┤

&#x20;   │              AI RESPONSE               │

&#x20;   │                                         │

&#x20;   │  EC2 instances:                         │

&#x20;   │                                         │

&#x20;   │  i-xxxxxxxxxxxx    running    t3.micro │

&#x20;   │                                         │

&#x20;   └─────────────────────────────────────────┘





\---



\# 25. AWS-Focused User Experience



The interface should focus on AWS infrastructure questions rather than generic AI chat.



Examples of useful prompts:



&#x20;   Show me all my EC2 instances



&#x20;   Which EC2 instances are running?



&#x20;   Check CPU utilization



&#x20;   Show my CloudWatch alarms



&#x20;   Show recent CloudTrail activity



&#x20;   Check AWS costs for the last 7 days



&#x20;   Perform a complete AWS health check



&#x20;   Are there any security concerns?



&#x20;   Are there any monitoring gaps?



\---



\# 26. AI DevOps Dashboard Concept



The interface can present the result using sections such as:



&#x20;   OVERALL HEALTH



&#x20;   COMPUTE



&#x20;   MONITORING



&#x20;   SECURITY



&#x20;   CLOUDTRAIL



&#x20;   COST



&#x20;   RECOMMENDATIONS





The information comes from the AI analysis of actual AWS data.



\---



\# 27. Important Data Principle



The frontend should display the backend's actual response.



It should not independently calculate AWS health.



The architecture is:



&#x20;   AWS data

&#x20;      |

&#x20;      v

&#x20;   MCP

&#x20;      |

&#x20;      v

&#x20;   Claude

&#x20;      |

&#x20;      v

&#x20;   DevOps analysis

&#x20;      |

&#x20;      v

&#x20;   FastAPI

&#x20;      |

&#x20;      v

&#x20;   Frontend



The frontend is primarily responsible for presentation.



\---



\# 28. Public Deployment



The project is intended to eventually be publicly available.



A public deployment should NOT expose:



&#x20;   AWS credentials



&#x20;   Anthropic API key



&#x20;   AWS profile credentials



&#x20;   Private configuration





The frontend can be public while the backend remains responsible for secure API access.



\---



\# 29. GitHub



The public GitHub repository should contain:



&#x20;   frontend source code



&#x20;   backend source code



&#x20;   MCP server



&#x20;   agent code



&#x20;   documentation



&#x20;   requirements.txt



&#x20;   .gitignore



&#x20;   .env.example





The repository should NOT contain:



&#x20;   .env



&#x20;   API keys



&#x20;   AWS credentials



&#x20;   private secrets





\---



\# 30. Environment Configuration



For local development:



&#x20;   .env



For public source code:



&#x20;   .env.example





Example:



&#x20;   ANTHROPIC\_API\_KEY=your\_anthropic\_api\_key



&#x20;   AWS\_PROFILE=neaura-mcp



&#x20;   AWS\_DEFAULT\_REGION=ap-south-1





The real values remain outside GitHub.



\---



\# 31. Frontend and Microsoft Teams



The backend API makes future Microsoft Teams integration possible.



The architecture can become:



&#x20;   Microsoft Teams

&#x20;         |

&#x20;         v

&#x20;     Teams Bot

&#x20;         |

&#x20;         v

&#x20;      FastAPI

&#x20;         |

&#x20;         v

&#x20;   LangChain Agent

&#x20;         |

&#x20;         v

&#x20;      Claude

&#x20;         |

&#x20;         v

&#x20;       MCP

&#x20;         |

&#x20;         v

&#x20;       AWS





The same AWS AI DevOps engine can therefore potentially serve:



&#x20;   Web UI



&#x20;   CLI



&#x20;   Microsoft Teams





\---



\# 32. Why the Backend Should Be Shared



The AI logic should remain centralized.



Instead of creating separate AWS AI logic for:



&#x20;   Web



&#x20;   Teams



&#x20;   CLI





all clients can use:



&#x20;   FastAPI

&#x20;       |

&#x20;       v

&#x20;   AI DevOps Engine





This prevents duplicate code.



\---



\# 33. Example Multi-Client Architecture



&#x20;                        AI DEVOPS ENGINE

&#x20;                               |

&#x20;            +------------------+------------------+

&#x20;            |                  |                  |

&#x20;            v                  v                  v

&#x20;         Web UI              CLI             Teams

&#x20;            |                  |                  |

&#x20;            +------------------+------------------+

&#x20;                               |

&#x20;                               v

&#x20;                            FastAPI

&#x20;                               |

&#x20;                               v

&#x20;                         LangChain Agent

&#x20;                               |

&#x20;                               v

&#x20;                             Claude

&#x20;                               |

&#x20;                               v

&#x20;                              MCP

&#x20;                               |

&#x20;                               v

&#x20;                              AWS





\---



\# 34. Frontend Request Example



User enters:



&#x20;   perform a complete AWS health check





Frontend:



&#x20;   POST /api/chat



Backend:



&#x20;   receives question



AI:



&#x20;   analyzes the question



MCP:



&#x20;   retrieves AWS information



Claude:



&#x20;   analyzes AWS results



Backend:



&#x20;   returns the report



Frontend:



&#x20;   displays the report





\---



\# 35. Response Presentation



The frontend should ideally present the AI response in a readable format.



For example:



&#x20;   AWS HEALTH

&#x20;   ─────────────────



&#x20;   Overall Status: MEDIUM



&#x20;   COMPUTE

&#x20;   2 EC2 instances running



&#x20;   MONITORING

&#x20;   0 CloudWatch alarms



&#x20;   SECURITY

&#x20;   Review public IP exposure



&#x20;   COST

&#x20;   Minimal current usage



&#x20;   RECOMMENDATIONS

&#x20;   Configure CloudWatch alarms





The exact response format is generated by the backend/AI.



\---



\# 36. Loading Experience



The user should receive immediate feedback after submitting a question.



Example:



&#x20;   User:

&#x20;   Perform a complete AWS health check.



&#x20;   UI:

&#x20;   ┌───────────────────────────────┐

&#x20;   │ Analyzing AWS infrastructure… │

&#x20;   └───────────────────────────────┘





Once complete:



&#x20;   UI:

&#x20;   ┌───────────────────────────────┐

&#x20;   │ AWS Health Report             │

&#x20;   │                               │

&#x20;   │ Overall Status: HEALTHY       │

&#x20;   │ ...                           │

&#x20;   └───────────────────────────────┘





\---



\# 37. Error Experience



If the AI provider fails, the UI should not simply remain in a loading state.



Example:



&#x20;   Unable to complete analysis.



&#x20;   AI provider error:

&#x20;   Anthropic API credit balance is too low.





If MCP fails:



&#x20;   Unable to retrieve AWS infrastructure data.



If the backend is unavailable:



&#x20;   Backend unavailable.

&#x20;   Please check the API server.





\---



\# 38. Frontend Security Rules



Never expose:



&#x20;   AWS\_ACCESS\_KEY\_ID



&#x20;   AWS\_SECRET\_ACCESS\_KEY



&#x20;   AWS\_SESSION\_TOKEN



&#x20;   ANTHROPIC\_API\_KEY



Never place them in:



&#x20;   HTML



&#x20;   JavaScript



&#x20;   CSS



&#x20;   frontend configuration



&#x20;   GitHub repository





\---



\# 39. Frontend Performance



The frontend should avoid making unnecessary API requests.



A user question should normally result in:



&#x20;   1 request

&#x20;       |

&#x20;       v

&#x20;   /api/chat





The backend handles the required AI/MCP/AWS calls.



The frontend should not repeatedly poll unless the application specifically requires it.



\---



\# 40. Current Local Development



The backend is currently available locally at:



&#x20;   http://127.0.0.1:8000





FastAPI documentation:



&#x20;   http://127.0.0.1:8000/docs





Health:



&#x20;   http://127.0.0.1:8000/api/health





The frontend communicates with the backend through the API.



\---



\# 41. Frontend Development Workflow



Start the backend:



&#x20;   .venv\\Scripts\\activate



&#x20;   python -m uvicorn backend.main:app --reload





Verify:



&#x20;   http://127.0.0.1:8000/docs





Then start/open the frontend.



Enter:



&#x20;   show me all my EC2 instances





Submit.



The frontend calls:



&#x20;   POST /api/chat





The backend processes the request.



The result is displayed in the browser.



\---



\# 42. Troubleshooting Checklist



If the frontend does not respond:



&#x20;   \[ ] Is the virtual environment activated?



&#x20;   \[ ] Is FastAPI running?



&#x20;   \[ ] Does /api/health work?



&#x20;   \[ ] Does /docs open?



&#x20;   \[ ] Does /api/chat work in Swagger?



&#x20;   \[ ] Are MCP tools loading?



&#x20;   \[ ] Does test\_real\_mcp.py work?



&#x20;   \[ ] Does test\_claude.py work?



&#x20;   \[ ] Is the Anthropic API credit available?



&#x20;   \[ ] Is CORS configured correctly?



&#x20;   \[ ] Is the frontend calling the correct backend URL?





\---



\# 43. Important Commands



Activate environment:



&#x20;   .venv\\Scripts\\activate





Start FastAPI:



&#x20;   python -m uvicorn backend.main:app --reload





Check Python:



&#x20;   python -c "import sys; print(sys.executable)"





Test Claude:



&#x20;   python test\_claude.py





Test MCP:



&#x20;   python test\_real\_mcp.py





Run complete CLI agent:



&#x20;   python aws\_agent.py





Open Swagger:



&#x20;   http://127.0.0.1:8000/docs





Open health endpoint:



&#x20;   http://127.0.0.1:8000/api/health





\---



\# 44. Final Architecture



&#x20;   ┌────────────────────────────────────┐

&#x20;   │               USER                 │

&#x20;   └──────────────────┬─────────────────┘

&#x20;                      |

&#x20;                      v

&#x20;   ┌────────────────────────────────────┐

&#x20;   │             WEB UI                 │

&#x20;   │                                    │

&#x20;   │  "Perform AWS health check"        │

&#x20;   └──────────────────┬─────────────────┘

&#x20;                      |

&#x20;                      | POST /api/chat

&#x20;                      v

&#x20;   ┌────────────────────────────────────┐

&#x20;   │             FASTAPI                │

&#x20;   └──────────────────┬─────────────────┘

&#x20;                      |

&#x20;                      v

&#x20;   ┌────────────────────────────────────┐

&#x20;   │          LANGCHAIN AGENT           │

&#x20;   └──────────────────┬─────────────────┘

&#x20;                      |

&#x20;                      v

&#x20;   ┌────────────────────────────────────┐

&#x20;   │          CLAUDE HAIKU 4.5          │

&#x20;   └──────────────────┬─────────────────┘

&#x20;                      |

&#x20;                      v

&#x20;   ┌────────────────────────────────────┐

&#x20;   │            MCP CLIENT              │

&#x20;   └──────────────────┬─────────────────┘

&#x20;                      |

&#x20;                      v

&#x20;   ┌────────────────────────────────────┐

&#x20;   │            MCP SERVER              │

&#x20;   └──────────────────┬─────────────────┘

&#x20;                      |

&#x20;                      v

&#x20;   ┌────────────────────────────────────┐

&#x20;   │               AWS                  │

&#x20;   │                                    │

&#x20;   │ EC2 | CloudWatch | CloudTrail      │

&#x20;   │ Health | Cost                     │

&#x20;   └──────────────────┬─────────────────┘

&#x20;                      |

&#x20;                      v

&#x20;                 AWS DATA

&#x20;                      |

&#x20;                      v

&#x20;                   CLAUDE

&#x20;                      |

&#x20;                      v

&#x20;                 AI ANALYSIS

&#x20;                      |

&#x20;                      v

&#x20;                   FASTAPI

&#x20;                      |

&#x20;                      v

&#x20;                 WEB UI

&#x20;                      |

&#x20;                      v

&#x20;                    USER





\---



\# 45. Final Understanding



The frontend is the presentation layer of the AI DevOps project.



It does not own:



&#x20;   AWS access



&#x20;   MCP



&#x20;   Claude authentication



&#x20;   AWS credentials



Instead, it provides a simple interface for the user.



The complete architecture is:



&#x20;   USER

&#x20;     ↓

&#x20;   FRONTEND

&#x20;     ↓

&#x20;   FASTAPI

&#x20;     ↓

&#x20;   LANGCHAIN

&#x20;     ↓

&#x20;   CLAUDE

&#x20;     ↓

&#x20;   MCP CLIENT

&#x20;     ↓

&#x20;   MCP SERVER

&#x20;     ↓

&#x20;   BOTO3

&#x20;     ↓

&#x20;   AWS

&#x20;     ↓

&#x20;   AWS DATA

&#x20;     ↓

&#x20;   CLAUDE ANALYSIS

&#x20;     ↓

&#x20;   FASTAPI

&#x20;     ↓

&#x20;   FRONTEND

&#x20;     ↓

&#x20;   USER



The frontend therefore turns the underlying AI/MCP/AWS infrastructure into a usable AWS DevOps assistant.

