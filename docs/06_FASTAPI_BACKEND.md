\# FastAPI Backend — AI DevOps Web API



\## 1. Purpose



The FastAPI backend provides the HTTP API layer for the NeauraBuild AI DevOps project.



Before FastAPI was introduced, the project worked through the command line:



&#x20;   You:

&#x20;   show me all my EC2 instances



&#x20;   AI:

&#x20;   \[AWS DevOps response]



FastAPI allows the same AI functionality to be accessed by a web frontend.



The architecture becomes:



&#x20;   Web Browser

&#x20;        |

&#x20;        | HTTP

&#x20;        v

&#x20;   FastAPI Backend

&#x20;        |

&#x20;        v

&#x20;   AI Agent

&#x20;        |

&#x20;        v

&#x20;   MCP Client

&#x20;        |

&#x20;        v

&#x20;   MCP Server

&#x20;        |

&#x20;        v

&#x20;   AWS





\---



\# 2. Why FastAPI Was Added



The CLI application is useful for development and testing.



However, a web-based interface provides:



\- A graphical user interface

\- Natural-language AWS queries

\- A centralized API

\- Easier integration with other applications

\- A foundation for Microsoft Teams integration

\- A cleaner way to demonstrate the project



Therefore the project was extended from:



&#x20;   CLI AI Agent



to:



&#x20;   Web Application + API + AI Agent





\---



\# 3. FastAPI



FastAPI is the Python web framework used for the backend.



The backend application creates a FastAPI application object.



Conceptually:



&#x20;   from fastapi import FastAPI



&#x20;   app = FastAPI(...)





The application then exposes HTTP endpoints.





\---



\# 4. Backend Directory



The backend code is located under:



&#x20;   backend/



The primary application file is:



&#x20;   backend/main.py





Therefore the backend entry point is:



&#x20;   backend.main:app





\---



\# 5. Starting the Backend



The development server is started using:



&#x20;   python -m uvicorn backend.main:app --reload





This command contains several parts:



&#x20;   python



Runs Python.



&#x20;   -m uvicorn



Runs Uvicorn as a Python module.



&#x20;   backend.main:app



Means:



&#x20;   backend

&#x20;      |

&#x20;      v

&#x20;   main.py

&#x20;      |

&#x20;      v

&#x20;   app



&#x20;   --reload



Automatically reloads the server when Python source files change.





\---



\# 6. Uvicorn



Uvicorn is the ASGI server used to run FastAPI.



The architecture is:



&#x20;   FastAPI

&#x20;      |

&#x20;      v

&#x20;   ASGI

&#x20;      |

&#x20;      v

&#x20;   Uvicorn

&#x20;      |

&#x20;      v

&#x20;   HTTP server





Uvicorn handles incoming HTTP requests and passes them to FastAPI.





\---



\# 7. Successful Server Startup



The backend successfully started with output similar to:



&#x20;   INFO: Will watch for changes in these directories:

&#x20;   \['C:\\Users\\NAMAN VAYA\\ai-devops-mcp']



&#x20;   INFO: Uvicorn running on

&#x20;   http://127.0.0.1:8000



&#x20;   INFO: Started reloader process



&#x20;   INFO: Started server process



&#x20;   INFO: Waiting for application startup.



&#x20;   INFO: Application startup complete.





This confirms that FastAPI successfully started.





\---



\# 8. Local Backend Address



The development server runs at:



&#x20;   http://127.0.0.1:8000





`127.0.0.1` means the server is accessible from the local machine.



Port:



&#x20;   8000





Therefore:



&#x20;   http://127.0.0.1:8000





is the local backend base URL.





\---



\# 9. FastAPI Swagger Documentation



FastAPI automatically provides interactive API documentation.



Open:



&#x20;   http://127.0.0.1:8000/docs





The browser loads the Swagger UI.



The server successfully returned:



&#x20;   GET /docs

&#x20;   200 OK





This confirmed that the FastAPI application was running correctly.





\---



\# 10. OpenAPI Specification



FastAPI also exposes:



&#x20;   /openapi.json





The project successfully returned:



&#x20;   GET /openapi.json

&#x20;   200 OK





This means FastAPI generated the OpenAPI schema for the backend.





\---



\# 11. API Endpoints



The backend provides API endpoints for the web application.



The primary endpoints are:



&#x20;   GET /api/health



and:



&#x20;   POST /api/chat





The architecture is:



&#x20;   Browser

&#x20;      |

&#x20;      +---- GET /api/health

&#x20;      |

&#x20;      +---- POST /api/chat

&#x20;                   |

&#x20;                   v

&#x20;                AI Agent





\---



\# 12. Health Endpoint



Endpoint:



&#x20;   GET /api/health





Purpose:



Checks whether the backend is running.



The endpoint can return information such as:



&#x20;   status



&#x20;   service



&#x20;   aws\_region





The expected status is:



&#x20;   healthy





\---



\# 13. Why a Health Endpoint Is Useful



A health endpoint is useful for:



\- Monitoring

\- Deployment checks

\- Load balancers

\- Container orchestration

\- Troubleshooting

\- Frontend/backend connectivity checks



For example:



&#x20;   Browser

&#x20;      |

&#x20;      v

&#x20;   /api/health

&#x20;      |

&#x20;      v

&#x20;   Backend running?

&#x20;      |

&#x20;      +---- yes --> healthy

&#x20;      |

&#x20;      +---- no --> service unavailable





\---



\# 14. Chat Endpoint



The main AI endpoint is:



&#x20;   POST /api/chat





This endpoint receives a user's AWS/DevOps question.



Example:



&#x20;   show me all my EC2 instances





The backend passes the question to the AI agent.





\---



\# 15. Chat Request Flow



The complete request flow is:



&#x20;   User

&#x20;     |

&#x20;     v

&#x20;   Web Interface

&#x20;     |

&#x20;     | POST /api/chat

&#x20;     v

&#x20;   FastAPI

&#x20;     |

&#x20;     v

&#x20;   AI Agent

&#x20;     |

&#x20;     v

&#x20;   Claude

&#x20;     |

&#x20;     v

&#x20;   MCP Tool

&#x20;     |

&#x20;     v

&#x20;   AWS

&#x20;     |

&#x20;     v

&#x20;   Result

&#x20;     |

&#x20;     v

&#x20;   Claude

&#x20;     |

&#x20;     v

&#x20;   FastAPI

&#x20;     |

&#x20;     v

&#x20;   Web Interface

&#x20;     |

&#x20;     v

&#x20;   User





\---



\# 16. Example Chat Request



The frontend can send a request conceptually like:



&#x20;   {

&#x20;       "message": "show me all my EC2 instances"

&#x20;   }





The backend receives the question.



The exact request model depends on the implementation in:



&#x20;   backend/main.py





The important concept is that the user's natural-language question becomes the input to the AI agent.





\---



\# 17. AI Processing



After receiving the question, the backend performs the AI workflow:



&#x20;   User question

&#x20;       |

&#x20;       v

&#x20;   Load/initialize MCP tools

&#x20;       |

&#x20;       v

&#x20;   Create/use AI agent

&#x20;       |

&#x20;       v

&#x20;   Claude

&#x20;       |

&#x20;       v

&#x20;   Tool selection

&#x20;       |

&#x20;       v

&#x20;   AWS MCP

&#x20;       |

&#x20;       v

&#x20;   AWS data

&#x20;       |

&#x20;       v

&#x20;   Claude analysis

&#x20;       |

&#x20;       v

&#x20;   Response





\---



\# 18. MCP Tools Available to the Backend



The backend can use the same AWS MCP tools used by the CLI agent:



&#x20;   list\_ec2\_instances



&#x20;   get\_cloudwatch\_metrics



&#x20;   get\_cloudwatch\_alarms



&#x20;   get\_cloudtrail\_events



&#x20;   get\_aws\_health\_summary



&#x20;   get\_aws\_cost\_summary





This means the web application does not need separate AWS logic.



It reuses the existing MCP architecture.





\---



\# 19. Important Architecture Principle



The frontend does NOT directly communicate with AWS.



Incorrect:



&#x20;   Browser

&#x20;      |

&#x20;      v

&#x20;   AWS





Correct:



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





This keeps AWS credentials and the Anthropic API key on the server side.





\---



\# 20. API Key Security



The Anthropic API key is stored in:



&#x20;   .env





It must remain on the backend.



The frontend must never contain:



&#x20;   ANTHROPIC\_API\_KEY





The browser should only send the user's question.



The backend is responsible for communicating with Anthropic.





\---



\# 21. Environment Configuration



The project uses:



&#x20;   AWS\_PROFILE=neaura-mcp



&#x20;   AWS\_DEFAULT\_REGION=ap-south-1



&#x20;   ANTHROPIC\_API\_KEY=<private>





The `.env` file is intended for local/private configuration.



It must not be committed to the public GitHub repository.





\---



\# 22. Loading Environment Variables



The project installed:



&#x20;   python-dotenv





Command:



&#x20;   python -m pip install python-dotenv





The package allows Python applications to load values from:



&#x20;   .env





The project verified the configuration with:



&#x20;   python -c "from dotenv import load\_dotenv; import os; load\_dotenv(); print('Anthropic key configured:', bool(os.getenv('ANTHROPIC\_API\_KEY'))); print('AWS profile:', os.getenv('AWS\_PROFILE')); print('AWS region:', os.getenv('AWS\_DEFAULT\_REGION'))"





Expected:



&#x20;   Anthropic key configured: True

&#x20;   AWS profile: neaura-mcp

&#x20;   AWS region: ap-south-1





\---



\# 23. FastAPI + Anthropic



The backend uses the Anthropic-powered LangChain agent.



The relationship is:



&#x20;   FastAPI

&#x20;      |

&#x20;      v

&#x20;   LangChain

&#x20;      |

&#x20;      v

&#x20;   ChatAnthropic

&#x20;      |

&#x20;      v

&#x20;   Claude

&#x20;      |

&#x20;      v

&#x20;   MCP Tools





FastAPI itself is not the AI model.



It is the HTTP/API layer.





\---



\# 24. Anthropic API Error During Web Testing



While testing the web backend, the server successfully received the user's request.



Example:



&#x20;   User question:

&#x20;   show me all my EC2 instances





The backend loaded the MCP tools successfully:



&#x20;   MCP tools loaded:



&#x20;   - list\_ec2\_instances

&#x20;   - get\_cloudwatch\_metrics

&#x20;   - get\_cloudwatch\_alarms

&#x20;   - get\_cloudtrail\_events

&#x20;   - get\_aws\_health\_summary

&#x20;   - get\_aws\_cost\_summary





However, Claude returned:



&#x20;   BadRequestError



with:



&#x20;   Your credit balance is too low to access the Anthropic API.

&#x20;   Please go to Plans \& Billing to upgrade or purchase credits.





This is an AI provider billing/credit issue.



It is not an MCP tool discovery problem.





\---



\# 25. Important Debugging Observation



The logs showed:



&#x20;   Loading AWS MCP tools...



followed by:



&#x20;   MCP tools loaded:



&#x20;   - list\_ec2\_instances

&#x20;   - get\_cloudwatch\_metrics

&#x20;   - get\_cloudwatch\_alarms

&#x20;   - get\_cloudtrail\_events

&#x20;   - get\_aws\_health\_summary

&#x20;   - get\_aws\_cost\_summary





This proves that:



&#x20;   FastAPI

&#x20;      |

&#x20;      v

&#x20;   MCP Client

&#x20;      |

&#x20;      v

&#x20;   MCP Server

&#x20;      |

&#x20;      v

&#x20;   AWS Tools





was working.



The failure happened afterward when calling the Anthropic API.





\---



\# 26. HTTP Status vs Application Error



During the test, the log showed:



&#x20;   POST /api/chat HTTP/1.1

&#x20;   200 OK





while the application also logged the Anthropic error.



This means the HTTP request itself reached the FastAPI endpoint successfully.



However, the application-level AI operation failed.



This demonstrates why HTTP status alone should not be treated as proof that the complete AI request succeeded.



A production implementation should ideally return an appropriate error status when the AI provider fails.





\---



\# 27. Backend Error Layers



The backend can encounter errors at several layers.



&#x20;   Browser

&#x20;      |

&#x20;      v

&#x20;   FastAPI

&#x20;      |

&#x20;      +---- request validation

&#x20;      |

&#x20;      v

&#x20;   AI Agent

&#x20;      |

&#x20;      +---- LangChain error

&#x20;      |

&#x20;      v

&#x20;   Anthropic

&#x20;      |

&#x20;      +---- API/credit/model error

&#x20;      |

&#x20;      v

&#x20;   MCP

&#x20;      |

&#x20;      +---- connection/tool error

&#x20;      |

&#x20;      v

&#x20;   AWS

&#x20;      |

&#x20;      +---- permission/credential/API error





Each layer should be debugged independently.





\---



\# 28. Testing the Backend



Start the backend:



&#x20;   python -m uvicorn backend.main:app --reload





Then open:



&#x20;   http://127.0.0.1:8000/docs





Use Swagger UI to test the endpoints.





\---



\# 29. Testing Health



Open:



&#x20;   http://127.0.0.1:8000/docs





Find:



&#x20;   GET /api/health





Click:



&#x20;   Try it out





Then:



&#x20;   Execute





The endpoint should return the health response.





\---



\# 30. Testing Chat



In Swagger UI:



&#x20;   POST /api/chat





Click:



&#x20;   Try it out





Provide a question such as:



&#x20;   show me all my EC2 instances





Then click:



&#x20;   Execute





The backend should process the question through the AI agent.





\---



\# 31. Direct Browser Testing



The health endpoint can also be opened directly:



&#x20;   http://127.0.0.1:8000/api/health





The chat endpoint is generally tested using:



\- Swagger UI

\- Frontend

\- curl

\- Postman



because it requires a POST request with request data.





\---



\# 32. curl Testing



A basic health request can be tested using:



&#x20;   curl http://127.0.0.1:8000/api/health





A chat request can be tested conceptually using:



&#x20;   curl -X POST http://127.0.0.1:8000/api/chat ^

&#x20;     -H "Content-Type: application/json" ^

&#x20;     -d "{\\"message\\":\\"show me all my EC2 instances\\"}"





The exact JSON field must match the request model defined by:



&#x20;   backend/main.py





\---



\# 33. CORS



When a frontend runs on a different origin/port from the backend, browser security policies can prevent requests.



For example:



&#x20;   Frontend:

&#x20;   http://127.0.0.1:5500



&#x20;   Backend:

&#x20;   http://127.0.0.1:8000





These are different origins.



FastAPI can therefore use CORS middleware when required.



The exact CORS configuration should be based on the implementation in:



&#x20;   backend/main.py





For production, avoid allowing unrestricted origins unless there is a specific reason.





\---



\# 34. Frontend-to-Backend Architecture



The web application uses:



&#x20;   Frontend

&#x20;       |

&#x20;       | HTTP POST

&#x20;       v

&#x20;   /api/chat

&#x20;       |

&#x20;       v

&#x20;   FastAPI

&#x20;       |

&#x20;       v

&#x20;   Claude

&#x20;       |

&#x20;       v

&#x20;   MCP

&#x20;       |

&#x20;       v

&#x20;   AWS





The frontend does not need to understand:



&#x20;   boto3



&#x20;   AWS credentials



&#x20;   MCP protocol



&#x20;   Anthropic authentication





The backend hides these implementation details.





\---



\# 35. Why the Backend Is Important



The backend acts as the secure server-side boundary.



It protects:



&#x20;   AWS credentials



&#x20;   Anthropic API key



&#x20;   MCP implementation



&#x20;   AWS API logic





The browser only interacts with HTTP endpoints.





\---



\# 36. Development Server vs Production



The command:



&#x20;   python -m uvicorn backend.main:app --reload





is intended for development.



The:



&#x20;   --reload





option is convenient during development because code changes automatically restart the server.



It should generally not be used as the production process.





\---



\# 37. Local Architecture



During development:



&#x20;   Windows PC

&#x20;      |

&#x20;      +----------------------+

&#x20;      |                      |

&#x20;      v                      v

&#x20;   Browser               FastAPI

&#x20;                             |

&#x20;                             v

&#x20;                        AWS Agent

&#x20;                             |

&#x20;                             v

&#x20;                        MCP Client

&#x20;                             |

&#x20;                             v

&#x20;                        MCP Server

&#x20;                             |

&#x20;                             v

&#x20;                            AWS





\---



\# 38. Current Local URLs



Backend:



&#x20;   http://127.0.0.1:8000





Swagger:



&#x20;   http://127.0.0.1:8000/docs





OpenAPI:



&#x20;   http://127.0.0.1:8000/openapi.json





Health:



&#x20;   http://127.0.0.1:8000/api/health





The frontend may run separately depending on the development server being used.





\---



\# 39. FastAPI Commands



Install FastAPI and Uvicorn:



&#x20;   python -m pip install fastapi uvicorn





Start backend:



&#x20;   python -m uvicorn backend.main:app --reload





Stop backend:



&#x20;   CTRL + C





Open Swagger:



&#x20;   http://127.0.0.1:8000/docs





Open health endpoint:



&#x20;   http://127.0.0.1:8000/api/health





\---



\# 40. Development Troubleshooting



\## Problem: Uvicorn command not found



Use:



&#x20;   python -m uvicorn backend.main:app --reload





This ensures Uvicorn is executed through the active Python environment.





\---



\## Problem: Wrong Python environment



Check:



&#x20;   python -c "import sys; print(sys.executable)"





Expected path should contain:



&#x20;   .venv\\Scripts\\python.exe





If it does not, activate:



&#x20;   .venv\\Scripts\\activate





\---



\## Problem: Backend starts but chat fails



First check:



&#x20;   /api/health





If health works, test:



&#x20;   /docs





Then check whether MCP tools load.



If MCP tools load but Claude fails, investigate the Anthropic API.





\---



\## Problem: MCP tools are unavailable



Test separately:



&#x20;   python test\_real\_mcp.py





If that test fails, troubleshoot the MCP/AWS layer before troubleshooting FastAPI.





\---



\## Problem: Anthropic credit error



If the backend returns:



&#x20;   Your credit balance is too low to access the Anthropic API.





The MCP/AWS layer may still be working.



The problem is with the Anthropic API account/credit availability.





\---



\# 41. Debugging Order



When the web application does not work, troubleshoot in this order:



&#x20;   1. Python environment



&#x20;       python -c "import sys; print(sys.executable)"





&#x20;   2. AWS identity



&#x20;       aws sts get-caller-identity --profile neaura-mcp





&#x20;   3. Real MCP



&#x20;       python test\_real\_mcp.py





&#x20;   4. Claude



&#x20;       python test\_claude.py





&#x20;   5. Complete CLI agent



&#x20;       python aws\_agent.py





&#x20;   6. FastAPI



&#x20;       python -m uvicorn backend.main:app --reload





&#x20;   7. Swagger



&#x20;       http://127.0.0.1:8000/docs





&#x20;   8. Frontend



&#x20;       Browser application





This prevents debugging multiple layers simultaneously.





\---



\# 42. Complete Request Flow



A user enters:



&#x20;   "show me all my EC2 instances"





The request travels through:



&#x20;   Browser

&#x20;      |

&#x20;      | POST /api/chat

&#x20;      v

&#x20;   FastAPI

&#x20;      |

&#x20;      v

&#x20;   Agent

&#x20;      |

&#x20;      v

&#x20;   Claude

&#x20;      |

&#x20;      | tool decision

&#x20;      v

&#x20;   MCP Client

&#x20;      |

&#x20;      v

&#x20;   MCP Server

&#x20;      |

&#x20;      v

&#x20;   list\_ec2\_instances()

&#x20;      |

&#x20;      v

&#x20;   boto3

&#x20;      |

&#x20;      v

&#x20;   AWS EC2

&#x20;      |

&#x20;      v

&#x20;   EC2 data

&#x20;      |

&#x20;      v

&#x20;   MCP

&#x20;      |

&#x20;      v

&#x20;   Claude

&#x20;      |

&#x20;      v

&#x20;   FastAPI

&#x20;      |

&#x20;      v

&#x20;   Browser

&#x20;      |

&#x20;      v

&#x20;   User





\---



\# 43. Web Application Security Model



The intended security boundary is:



&#x20;   PUBLIC

&#x20;      |

&#x20;      v

&#x20;   Frontend

&#x20;      |

&#x20;      v

&#x20;   FastAPI

&#x20;      |

&#x20;      v

&#x20;   Private credentials

&#x20;      |

&#x20;      +---- Anthropic API

&#x20;      |

&#x20;      +---- AWS

&#x20;      |

&#x20;      v

&#x20;   MCP Server





The following should never be exposed to the browser:



&#x20;   AWS\_SECRET\_ACCESS\_KEY



&#x20;   AWS\_ACCESS\_KEY\_ID



&#x20;   ANTHROPIC\_API\_KEY





\---



\# 44. Public Deployment Considerations



The project is intended to eventually be publicly available through GitHub/web deployment.



However, GitHub should contain:



&#x20;   Source code

&#x20;   Documentation

&#x20;   Configuration templates

&#x20;   .gitignore

&#x20;   requirements.txt





GitHub should NOT contain:



&#x20;   .env

&#x20;   API keys

&#x20;   AWS secrets

&#x20;   private credentials





A public repository should use something such as:



&#x20;   .env.example





containing placeholders.



Example:



&#x20;   AWS\_PROFILE=your-profile

&#x20;   AWS\_DEFAULT\_REGION=ap-south-1

&#x20;   ANTHROPIC\_API\_KEY=your-api-key





\---



\# 45. Important Production Difference



Local development:



&#x20;   Browser

&#x20;      |

&#x20;      v

&#x20;   127.0.0.1:8000





Public deployment:



&#x20;   Internet

&#x20;      |

&#x20;      v

&#x20;   HTTPS

&#x20;      |

&#x20;      v

&#x20;   Backend

&#x20;      |

&#x20;      v

&#x20;   AI Agent

&#x20;      |

&#x20;      v

&#x20;   MCP

&#x20;      |

&#x20;      v

&#x20;   AWS





A production deployment requires additional security such as:



\- HTTPS

\- Authentication

\- Rate limiting

\- Secret management

\- Restricted CORS

\- Logging

\- Error handling

\- IAM least privilege





These are separate from the basic local development implementation.





\---



\# 46. Microsoft Teams Integration Possibility



Because the backend exposes an HTTP API, the project can potentially be integrated with Microsoft Teams.



Conceptually:



&#x20;   Microsoft Teams

&#x20;         |

&#x20;         v

&#x20;     Bot / App

&#x20;         |

&#x20;         v

&#x20;      FastAPI

&#x20;         |

&#x20;         v

&#x20;     AI Agent

&#x20;         |

&#x20;         v

&#x20;        MCP

&#x20;         |

&#x20;         v

&#x20;        AWS





A Teams user could ask:



&#x20;   "What is the current AWS health status?"





The backend could process the question using the same AI/MCP infrastructure.





\---



\# 47. Why API Architecture Helps Teams



The AI logic is not tied directly to the browser.



Instead, the backend provides an API.



Therefore multiple clients can potentially use the same backend:



&#x20;   Web UI

&#x20;      |

&#x20;      +---- FastAPI

&#x20;      |

&#x20;   Teams

&#x20;      |

&#x20;      +---- FastAPI

&#x20;      |

&#x20;   CLI

&#x20;      |

&#x20;      +---- Agent





This allows the AWS AI engine to become a reusable service.





\---



\# 48. Current Project Architecture



The project now has the following layers:



&#x20;   ┌───────────────────────────────┐

&#x20;   │            USER               │

&#x20;   └───────────────┬───────────────┘

&#x20;                   |

&#x20;         ┌─────────┴─────────┐

&#x20;         |                   |

&#x20;         v                   v

&#x20;      Web UI               CLI

&#x20;         |                   |

&#x20;         +---------+---------+

&#x20;                   |

&#x20;                   v

&#x20;         ┌───────────────────┐

&#x20;         │     FastAPI       │

&#x20;         │     Backend       │

&#x20;         └─────────┬─────────┘

&#x20;                   |

&#x20;                   v

&#x20;         ┌───────────────────┐

&#x20;         │   LangChain       │

&#x20;         │   AI Agent        │

&#x20;         └─────────┬─────────┘

&#x20;                   |

&#x20;                   v

&#x20;         ┌───────────────────┐

&#x20;         │ Claude Haiku 4.5  │

&#x20;         └─────────┬─────────┘

&#x20;                   |

&#x20;                   v

&#x20;         ┌───────────────────┐

&#x20;         │    MCP Client     │

&#x20;         └─────────┬─────────┘

&#x20;                   |

&#x20;                   v

&#x20;         ┌───────────────────┐

&#x20;         │    MCP Server     │

&#x20;         └─────────┬─────────┘

&#x20;                   |

&#x20;                   v

&#x20;         ┌───────────────────┐

&#x20;         │       AWS         │

&#x20;         │ EC2 / CW / CT /   │

&#x20;         │ Health / Cost     │

&#x20;         └───────────────────┘





\---



\# 49. Key Concepts



\## FastAPI



Python framework used to create the HTTP API.



\## Uvicorn



ASGI server used to run FastAPI.



\## Endpoint



A URL through which the application exposes functionality.



Examples:



&#x20;   /api/health



&#x20;   /api/chat





\## Request



Data sent by the client to the backend.



Example:



&#x20;   AWS question





\## Response



Data returned by the backend.



Example:



&#x20;   AI DevOps analysis





\## Swagger



Interactive API testing interface automatically provided by FastAPI.





\---



\# 50. Most Important Commands



Activate environment:



&#x20;   .venv\\Scripts\\activate





Start FastAPI:



&#x20;   python -m uvicorn backend.main:app --reload





Check Python:



&#x20;   python -c "import sys; print(sys.executable)"





Run MCP test:



&#x20;   python test\_real\_mcp.py





Run Claude test:



&#x20;   python test\_claude.py





Run complete CLI agent:



&#x20;   python aws\_agent.py





Open API documentation:



&#x20;   http://127.0.0.1:8000/docs





Open health endpoint:



&#x20;   http://127.0.0.1:8000/api/health





\---



\# 51. Final Understanding



FastAPI converts the AI DevOps project from a command-line program into a web-accessible backend.



The final request path is:



&#x20;   User

&#x20;     |

&#x20;     v

&#x20;   Web UI / Teams / CLI

&#x20;     |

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

&#x20;   boto3

&#x20;     |

&#x20;     v

&#x20;   AWS

&#x20;     |

&#x20;     v

&#x20;   Infrastructure Data

&#x20;     |

&#x20;     v

&#x20;   Claude Analysis

&#x20;     |

&#x20;     v

&#x20;   FastAPI Response

&#x20;     |

&#x20;     v

&#x20;   User





The backend therefore acts as the central API gateway for the AI DevOps system.

