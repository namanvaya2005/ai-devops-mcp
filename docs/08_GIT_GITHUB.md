\# GitHub Deployment — AI DevOps MCP Project



\## 1. Purpose



GitHub is used to version-control and publicly share the NeauraBuild AI DevOps project.



The repository contains:



\- AWS MCP server

\- MCP client

\- LangChain agent

\- Claude integration

\- FastAPI backend

\- Frontend

\- Tests

\- Configuration templates

\- Documentation



Sensitive credentials must remain outside the repository.



The intended architecture is:



&#x20;   Local Project

&#x20;        |

&#x20;        v

&#x20;      Git

&#x20;        |

&#x20;        v

&#x20;     GitHub

&#x20;        |

&#x20;        v

&#x20;   Public Source Code





\---



\# 2. Project Directory



The project is located at:



&#x20;   C:\\Users\\NAMAN VAYA\\ai-devops-mcp



The virtual environment is:



&#x20;   .venv





The `.venv` directory should not be committed to GitHub.



The Python dependencies are represented through:



&#x20;   requirements.txt





\---



\# 3. Git Initialization



Initially, the project was not a Git repository.



Running:



&#x20;   git status



returned:



&#x20;   fatal: not a git repository

&#x20;   (or any of the parent directories): .git





This indicated that Git had not yet been initialized in the project directory.





\---



\# 4. Git Initialization



The repository was then initialized using:



&#x20;   git init





This created the hidden:



&#x20;   .git





directory.



After initialization, Git could track the project files.





\---



\# 5. Checking Git Status



The command:



&#x20;   git status



was used repeatedly during development.



It shows:



\- Current branch

\- Modified files

\- Untracked files

\- Staged files

\- Commit status





Example:



&#x20;   git status





After the initial commit, the output became:



&#x20;   On branch master



&#x20;   nothing to commit, working tree clean





This means all tracked changes had been committed.





\---



\# 6. Git Ignore



A `.gitignore` file was created.



Its purpose is to prevent files that should remain local/private from being committed.



Important entries include:



&#x20;   .venv/



&#x20;   \_\_pycache\_\_/



&#x20;   \*.pyc



&#x20;   .env



&#x20;   .idea/



&#x20;   .vscode/





The exact `.gitignore` in the project should be treated as the source of truth.





\---



\# 7. Why .env Must Be Ignored



The `.env` file contains sensitive configuration.



For example:



&#x20;   ANTHROPIC\_API\_KEY=<private>



It may also contain:



&#x20;   AWS\_PROFILE



&#x20;   AWS\_DEFAULT\_REGION





The real `.env` file must NOT be uploaded to a public GitHub repository.





\---



\# 8. API Key Protection



The Anthropic API key is sensitive.



Never commit:



&#x20;   ANTHROPIC\_API\_KEY=sk-ant-...





to GitHub.



Never place it inside:



&#x20;   aws\_agent.py



&#x20;   backend/main.py



&#x20;   frontend JavaScript



&#x20;   HTML



&#x20;   README files



&#x20;   documentation





The key should remain in the local environment or a secure secret manager.





\---



\# 9. AWS Credentials Protection



AWS credentials must also never be committed.



Never upload:



&#x20;   AWS\_ACCESS\_KEY\_ID



&#x20;   AWS\_SECRET\_ACCESS\_KEY



&#x20;   AWS\_SESSION\_TOKEN





The project instead uses an AWS profile:



&#x20;   neaura-mcp





The local AWS credentials are managed outside the Git repository.





\---



\# 10. Security Search



During development, the project performed a source-code search for possible secrets.



Command:



&#x20;   findstr /S /I /N "AKIA ASIA sk-ant password secret token access\_key" \*.py \*.json





This was intended to identify possible credentials or secret-like strings inside Python and JSON files.





\---



\# 11. Important Limitation of Secret Searching



A text search is useful but is NOT a complete security guarantee.



It can produce:



\- Long output

\- False positives

\- Matches from normal words

\- Matches from package/configuration text



Therefore secrets should also be reviewed manually before publishing the repository.





\---



\# 12. Staging Files



The project used:



&#x20;   git add .





This stages all files that are not excluded by `.gitignore`.



Git then displayed the files under:



&#x20;   Changes to be committed





\---



\# 13. Files Staged



The initial project commit included files such as:



&#x20;   .gitignore



&#x20;   agent.py



&#x20;   aws\_agent.py



&#x20;   bedrock-policy.json



&#x20;   cost-policy.json



&#x20;   mcp\_server.py



&#x20;   requirements.txt



&#x20;   test\_aws.py



&#x20;   test\_bedrock.py



&#x20;   test\_claude.py



&#x20;   test\_mcp\_client.py



&#x20;   test\_mcp\_server.py



&#x20;   test\_real\_mcp.py





The exact contents of the repository can change as development continues.





\---



\# 14. Checking Staged Files



Command:



&#x20;   git status





was used to verify which files were staged.



Example:



&#x20;   Changes to be committed:



&#x20;       new file: .gitignore

&#x20;       new file: agent.py

&#x20;       new file: aws\_agent.py

&#x20;       new file: mcp\_server.py

&#x20;       new file: requirements.txt

&#x20;       ...





This provides a final opportunity to inspect what will enter the commit.





\---



\# 15. Initial Commit



The first commit was created using:



&#x20;   git commit -m "Initial AI DevOps MCP agent"





The commit represents the initial working version of the project.





\---



\# 16. Checking Clean Working Tree



After committing:



&#x20;   git status





returned:



&#x20;   On branch master

&#x20;   nothing to commit, working tree clean





This means:



&#x20;   Working files

&#x20;        |

&#x20;        v

&#x20;   Git tracking

&#x20;        |

&#x20;        v

&#x20;   Commit

&#x20;        |

&#x20;        v

&#x20;   No uncommitted changes





\---



\# 17. Git Branching



A feature branch was created using:



&#x20;   git checkout -b feature/devops-intelligence





Git responded:



&#x20;   Switched to a new branch

&#x20;   'feature/devops-intelligence'





The project therefore had:



&#x20;   master



and:



&#x20;   feature/devops-intelligence





\---



\# 18. Why Feature Branches Are Useful



The feature branch allows development to happen independently from the stable branch.



Architecture:



&#x20;   master

&#x20;      |

&#x20;      +---- stable version



&#x20;   feature/devops-intelligence

&#x20;      |

&#x20;      +---- new development





Changes can be tested before being merged into the main branch.





\---



\# 19. Checking Branches



Command:



&#x20;   git branch





The project showed:



&#x20;   \* feature/devops-intelligence

&#x20;     master





The `\*` indicates the currently active branch.





\---



\# 20. Current Development Branch



The project continued development on:



&#x20;   feature/devops-intelligence





This branch was used for improvements to the AI DevOps intelligence layer and web application.





\---



\# 21. Git Workflow



The basic workflow is:



&#x20;   1. Make changes.



&#x20;   2. Check status.



&#x20;       git status



&#x20;   3. Review changes.



&#x20;   4. Stage changes.



&#x20;       git add .



&#x20;   5. Commit changes.



&#x20;       git commit -m "Description"



&#x20;   6. Check status again.



&#x20;       git status





Expected final state:



&#x20;   working tree clean





\---



\# 22. Viewing Commit History



Use:



&#x20;   git log --oneline





This displays commits in compact form.



Example:



&#x20;   abc1234 Initial AI DevOps MCP agent





The exact commit hash depends on the repository.





\---



\# 23. Viewing Detailed Changes



To inspect unstaged changes:



&#x20;   git diff





To inspect staged changes:



&#x20;   git diff --cached





These commands are useful before committing.





\---



\# 24. Checking Remote Repository



After creating a GitHub repository, check the configured remote with:



&#x20;   git remote -v





If a remote exists, Git displays its fetch and push URLs.





\---



\# 25. Adding GitHub Remote



After creating the GitHub repository, a remote can be added with:



&#x20;   git remote add origin <GITHUB\_REPOSITORY\_URL>





Example format:



&#x20;   git remote add origin https://github.com/<username>/<repository>.git





The actual repository URL should be used.



Do not invent or document a fake repository URL.





\---



\# 26. Verify Remote



Run:



&#x20;   git remote -v





Expected structure:



&#x20;   origin  <repository-url> (fetch)

&#x20;   origin  <repository-url> (push)





\---



\# 27. Rename Branch to Main



If the GitHub repository is intended to use `main`, the local branch can be renamed:



&#x20;   git branch -M main





Then:



&#x20;   git branch





should show:



&#x20;   \* main





The project currently used `master` and also created:



&#x20;   feature/devops-intelligence





The final branch naming convention should be chosen before publishing.





\---



\# 28. Pushing to GitHub



After configuring the remote and branch:



&#x20;   git push -u origin main





For the feature branch:



&#x20;   git push -u origin feature/devops-intelligence





The exact branch being pushed should be intentionally selected.





\---



\# 29. Pulling Changes



If the GitHub repository contains changes that are not local:



&#x20;   git pull





For a specific branch:



&#x20;   git pull origin main





Always inspect changes before resolving conflicts.





\---



\# 30. GitHub Repository Structure



The public repository should eventually look similar to:



&#x20;   ai-devops-mcp/

&#x20;   |

&#x20;   ├── backend/

&#x20;   │   └── main.py

&#x20;   |

&#x20;   ├── docs/

&#x20;   │   ├── 01\_AWS\_SETUP.md

&#x20;   │   ├── 02\_MCP\_SERVER.md

&#x20;   │   ├── 03\_MCP\_CLIENT.md

&#x20;   │   ├── 04\_CLAUDE\_LANGCHAIN.md

&#x20;   │   ├── 05\_AWS\_AGENT.md

&#x20;   │   ├── 06\_FASTAPI\_BACKEND.md

&#x20;   │   ├── 07\_FRONTEND.md

&#x20;   │   └── 08\_GITHUB\_DEPLOYMENT.md

&#x20;   |

&#x20;   ├── frontend/

&#x20;   |

&#x20;   ├── mcp\_server.py

&#x20;   |

&#x20;   ├── aws\_agent.py

&#x20;   |

&#x20;   ├── agent.py

&#x20;   |

&#x20;   ├── requirements.txt

&#x20;   |

&#x20;   ├── .gitignore

&#x20;   |

&#x20;   ├── .env.example

&#x20;   |

&#x20;   └── README.md





The exact structure may change as the project develops.





\---



\# 31. Documentation



The `docs/` directory contains technical documentation.



Current documents:



&#x20;   01\_AWS\_SETUP.md



&#x20;   02\_MCP\_SERVER.md



&#x20;   03\_MCP\_CLIENT.md



&#x20;   04\_CLAUDE\_LANGCHAIN.md



&#x20;   05\_AWS\_AGENT.md



&#x20;   06\_FASTAPI\_BACKEND.md



&#x20;   07\_FRONTEND.md



&#x20;   08\_GITHUB\_DEPLOYMENT.md





The documentation explains the project from infrastructure through the web interface.





\---



\# 32. .env.example



A public repository should include:



&#x20;   .env.example





It should contain placeholders rather than real secrets.



Example:



&#x20;   AWS\_PROFILE=your-aws-profile



&#x20;   AWS\_DEFAULT\_REGION=ap-south-1



&#x20;   ANTHROPIC\_API\_KEY=your-anthropic-api-key





This shows other developers which configuration variables are required.





\---



\# 33. Real .env vs .env.example



Real local configuration:



&#x20;   .env



Contains:



&#x20;   real credentials





Public configuration template:



&#x20;   .env.example



Contains:



&#x20;   placeholders





Relationship:



&#x20;   .env

&#x20;      |

&#x20;      X

&#x20;      |

&#x20;   GitHub



but:



&#x20;   .env.example

&#x20;      |

&#x20;      v

&#x20;   GitHub





\---



\# 34. requirements.txt



The project generated:



&#x20;   requirements.txt





using:



&#x20;   python -m pip freeze > requirements.txt





This records the installed Python dependencies.





\---



\# 35. Why requirements.txt Is Important



A new developer can create a virtual environment and install dependencies using:



&#x20;   python -m pip install -r requirements.txt





This makes the project easier to reproduce.





\---



\# 36. Virtual Environment



The project uses:



&#x20;   .venv





The virtual environment should not be committed.



Instead:



&#x20;   requirements.txt





describes the dependencies.





The setup pattern is:



&#x20;   Create .venv

&#x20;        |

&#x20;        v

&#x20;   Activate .venv

&#x20;        |

&#x20;        v

&#x20;   pip install -r requirements.txt

&#x20;        |

&#x20;        v

&#x20;   Run application





\---



\# 37. Recommended New Machine Setup



A developer cloning the repository should:



&#x20;   1. Clone the repository.



&#x20;   2. Enter the project.



&#x20;   3. Create a virtual environment.



&#x20;   4. Activate it.



&#x20;   5. Install dependencies.



&#x20;   6. Configure .env.



&#x20;   7. Configure AWS credentials/profile.



&#x20;   8. Run tests.



&#x20;   9. Start the backend.





Example:



&#x20;   git clone <repository-url>



&#x20;   cd ai-devops-mcp



&#x20;   python -m venv .venv



&#x20;   .venv\\Scripts\\activate



&#x20;   python -m pip install -r requirements.txt





Then create:



&#x20;   .env





using:



&#x20;   .env.example





as the template.





\---



\# 38. AWS Setup on Another Machine



The AWS profile:



&#x20;   neaura-mcp





must exist on the developer's machine.



The profile can be configured using AWS CLI credentials/configuration.



Verify the identity with:



&#x20;   aws sts get-caller-identity --profile neaura-mcp





The output should correspond to the intended AWS account/identity.





\---



\# 39. Region



The infrastructure region is:



&#x20;   ap-south-1





The MCP server should use:



&#x20;   AWS\_DEFAULT\_REGION=ap-south-1





This corresponds to:



&#x20;   Asia Pacific (Mumbai)





\---



\# 40. GitHub Public Repository Security



Before making the repository public, verify:



&#x20;   \[ ] .env is ignored.



&#x20;   \[ ] .venv is ignored.



&#x20;   \[ ] No AWS access keys are present.



&#x20;   \[ ] No AWS secret keys are present.



&#x20;   \[ ] No Anthropic API key is present.



&#x20;   \[ ] No passwords are present.



&#x20;   \[ ] No private certificates are present.



&#x20;   \[ ] No private configuration files are present.



&#x20;   \[ ] Documentation does not contain real secrets.



&#x20;   \[ ] Test files do not contain real credentials.





\---



\# 41. Important Security Rule



Git history matters.



Simply deleting a secret from the latest version does not necessarily remove it from Git history.



For example:



&#x20;   Commit 1

&#x20;      |

&#x20;      +-- API key accidentally committed



&#x20;   Commit 2

&#x20;      |

&#x20;      +-- API key deleted





The secret may still exist in:



&#x20;   Commit 1





Therefore secrets should never be committed in the first place.





\---



\# 42. If a Secret Is Accidentally Committed



If a real credential is accidentally committed:



&#x20;   1. Stop using the credential.



&#x20;   2. Revoke/rotate the credential.



&#x20;   3. Remove the secret from the repository.



&#x20;   4. Review Git history.



&#x20;   5. Clean Git history if necessary.



&#x20;   6. Create a replacement credential.



Never assume deleting the file from the current working tree is sufficient.





\---



\# 43. Git Status Before Push



Always run:



&#x20;   git status





Then:



&#x20;   git diff --cached





Review the files.



Only after confirming that no sensitive files are staged should you push.





\---



\# 44. Recommended Pre-Push Checklist



Run:



&#x20;   git status



Then inspect:



&#x20;   git diff --cached





Check:



&#x20;   .env



&#x20;   AWS credentials



&#x20;   API keys



&#x20;   passwords



&#x20;   private configuration





Then:



&#x20;   git commit -m "Description"





Finally:



&#x20;   git push





\---



\# 45. Git Commit Convention



Commit messages should describe the change.



Examples:



&#x20;   git commit -m "Add FastAPI backend"



&#x20;   git commit -m "Add AWS health analysis"



&#x20;   git commit -m "Improve MCP tool handling"



&#x20;   git commit -m "Add frontend AWS dashboard"



&#x20;   git commit -m "Update project documentation"





Avoid meaningless messages such as:



&#x20;   git commit -m "changes"



&#x20;   git commit -m "test"



&#x20;   git commit -m "stuff"





\---



\# 46. Feature Development Workflow



The project's feature branch workflow is:



&#x20;   master/main

&#x20;       |

&#x20;       |

&#x20;       +-----------------------+

&#x20;                               |

&#x20;                               v

&#x20;                  feature/devops-intelligence

&#x20;                               |

&#x20;                        Develop changes

&#x20;                               |

&#x20;                        Test changes

&#x20;                               |

&#x20;                             Commit

&#x20;                               |

&#x20;                               v

&#x20;                        Review / Merge

&#x20;                               |

&#x20;                               v

&#x20;                          master/main





\---



\# 47. Why This Is Useful



Using feature branches makes the project more professional.



It allows:



\- Experimental development

\- Testing

\- Code review

\- Safer releases

\- Easier rollback

\- Separation of stable and experimental code





\---



\# 48. Current Project Git Milestone



The project successfully reached:



&#x20;   Git repository initialized



&#x20;   ↓



&#x20;   Files staged



&#x20;   ↓



&#x20;   Initial commit created



&#x20;   ↓



&#x20;   Working tree clean



&#x20;   ↓



&#x20;   Feature branch created



The feature branch is:



&#x20;   feature/devops-intelligence





\---



\# 49. Current Git State



The project previously showed:



&#x20;   On branch master



&#x20;   nothing to commit,

&#x20;   working tree clean





Then:



&#x20;   git checkout -b feature/devops-intelligence





resulted in:



&#x20;   Switched to a new branch

&#x20;   'feature/devops-intelligence'





The branch list showed:



&#x20;   \* feature/devops-intelligence

&#x20;     master





This confirmed that the feature branch was successfully created.





\---



\# 50. GitHub Deployment Architecture



The intended deployment flow is:



&#x20;   Developer

&#x20;      |

&#x20;      v

&#x20;   Local Project

&#x20;      |

&#x20;      v

&#x20;   Git

&#x20;      |

&#x20;      v

&#x20;   Feature Branch

&#x20;      |

&#x20;      v

&#x20;   Commit

&#x20;      |

&#x20;      v

&#x20;   GitHub

&#x20;      |

&#x20;      v

&#x20;   Public Repository





The GitHub repository then acts as the source-code repository for the project.





\---



\# 51. Public Repository Architecture



GitHub:



&#x20;   ┌───────────────────────────────────┐

&#x20;   │       AI DEVOPS MCP PROJECT       │

&#x20;   │                                   │

&#x20;   │ backend/                          │

&#x20;   │ frontend/                         │

&#x20;   │ docs/                             │

&#x20;   │ mcp\_server.py                     │

&#x20;   │ aws\_agent.py                      │

&#x20;   │ requirements.txt                  │

&#x20;   │ .gitignore                        │

&#x20;   │ .env.example                      │

&#x20;   │ README.md                         │

&#x20;   └───────────────────────────────────┘



Private:



&#x20;   .env

&#x20;   AWS credentials

&#x20;   Anthropic API key

&#x20;   local .venv





\---



\# 52. Git Commands Used During Development



Initialize repository:



&#x20;   git init





Check status:



&#x20;   git status





Stage a file:



&#x20;   git add <filename>





Stage all files:



&#x20;   git add .





Commit:



&#x20;   git commit -m "Initial AI DevOps MCP agent"





Create feature branch:



&#x20;   git checkout -b feature/devops-intelligence





List branches:



&#x20;   git branch





Check history:



&#x20;   git log --oneline





Check unstaged changes:



&#x20;   git diff





Check staged changes:



&#x20;   git diff --cached





Check remote:



&#x20;   git remote -v





Add remote:



&#x20;   git remote add origin <repository-url>





Push branch:



&#x20;   git push -u origin <branch>





Pull changes:



&#x20;   git pull





\---



\# 53. Important Windows Commands Used



Navigate into project:



&#x20;   cd C:\\Users\\NAMAN VAYA\\ai-devops-mcp





Activate virtual environment:



&#x20;   .venv\\Scripts\\activate





Open a Python file:



&#x20;   notepad aws\_agent.py





Open backend:



&#x20;   notepad backend\\main.py





Open environment file:



&#x20;   notepad .env





Open documentation:



&#x20;   notepad docs\\08\_GITHUB\_DEPLOYMENT.md





Search source files:



&#x20;   findstr /S /I /N "AKIA ASIA sk-ant password secret token access\_key" \*.py \*.json





Generate requirements:



&#x20;   python -m pip freeze > requirements.txt





\---



\# 54. Git + Development Workflow



The complete development process is:



&#x20;   Open terminal

&#x20;       |

&#x20;       v

&#x20;   cd ai-devops-mcp

&#x20;       |

&#x20;       v

&#x20;   .venv\\Scripts\\activate

&#x20;       |

&#x20;       v

&#x20;   Make changes

&#x20;       |

&#x20;       v

&#x20;   Test

&#x20;       |

&#x20;       v

&#x20;   git status

&#x20;       |

&#x20;       v

&#x20;   git diff

&#x20;       |

&#x20;       v

&#x20;   git add .

&#x20;       |

&#x20;       v

&#x20;   git diff --cached

&#x20;       |

&#x20;       v

&#x20;   git commit

&#x20;       |

&#x20;       v

&#x20;   git push





\---



\# 55. Final GitHub Architecture



The complete project source structure is:



&#x20;   ai-devops-mcp

&#x20;   │

&#x20;   ├── backend/

&#x20;   │   └── main.py

&#x20;   │

&#x20;   ├── frontend/

&#x20;   │

&#x20;   ├── docs/

&#x20;   │   ├── 01\_AWS\_SETUP.md

&#x20;   │   ├── 02\_MCP\_SERVER.md

&#x20;   │   ├── 03\_MCP\_CLIENT.md

&#x20;   │   ├── 04\_CLAUDE\_LANGCHAIN.md

&#x20;   │   ├── 05\_AWS\_AGENT.md

&#x20;   │   ├── 06\_FASTAPI\_BACKEND.md

&#x20;   │   ├── 07\_FRONTEND.md

&#x20;   │   └── 08\_GITHUB\_DEPLOYMENT.md

&#x20;   │

&#x20;   ├── mcp\_server.py

&#x20;   ├── aws\_agent.py

&#x20;   ├── agent.py

&#x20;   ├── requirements.txt

&#x20;   ├── .gitignore

&#x20;   ├── .env.example

&#x20;   └── README.md





Private/local:



&#x20;   .env

&#x20;   .venv/

&#x20;   AWS credentials





\---



\# 56. Final Security Boundary



The public GitHub repository contains:



&#x20;   CODE

&#x20;   DOCUMENTATION

&#x20;   CONFIGURATION TEMPLATES





The developer's machine contains:



&#x20;   REAL API KEYS

&#x20;   REAL AWS CREDENTIALS

&#x20;   PRIVATE CONFIGURATION





The relationship is:



&#x20;   GitHub

&#x20;      |

&#x20;      | public source

&#x20;      v

&#x20;   Application Code



&#x20;   Local Environment

&#x20;      |

&#x20;      | private secrets

&#x20;      v

&#x20;   Application Runtime





\---



\# 57. Final Understanding



Git is used to track the project's source code.



GitHub is used to store and share the repository.



Branches are used to separate development work.



Commits record changes.



`.gitignore` prevents sensitive/local files from being staged.



`.env` stores local secrets.



`.env.example` provides a safe configuration template.



`requirements.txt` records Python dependencies.



The overall workflow is:



&#x20;   DEVELOP

&#x20;      ↓

&#x20;   TEST

&#x20;      ↓

&#x20;   REVIEW

&#x20;      ↓

&#x20;   git add

&#x20;      ↓

&#x20;   git commit

&#x20;      ↓

&#x20;   git push

&#x20;      ↓

&#x20;   GITHUB





\---



\# 58. Final Project Architecture



The complete project now consists of:



&#x20;                        USER

&#x20;                          |

&#x20;                          v

&#x20;                    WEB FRONTEND

&#x20;                          |

&#x20;                          v

&#x20;                      FASTAPI

&#x20;                          |

&#x20;                          v

&#x20;                   LANGCHAIN AGENT

&#x20;                          |

&#x20;                          v

&#x20;                     CLAUDE 4.5

&#x20;                          |

&#x20;                          v

&#x20;                    MCP CLIENT

&#x20;                          |

&#x20;                          v

&#x20;                    MCP SERVER

&#x20;                          |

&#x20;                          v

&#x20;                        BOTO3

&#x20;                          |

&#x20;                          v

&#x20;                         AWS

&#x20;                          |

&#x20;                          v

&#x20;                AWS INFRASTRUCTURE

&#x20;                          |

&#x20;                          v

&#x20;                    AI ANALYSIS

&#x20;                          |

&#x20;                          v

&#x20;                        USER





Source control:



&#x20;                        PROJECT

&#x20;                          |

&#x20;                          v

&#x20;                         GIT

&#x20;                          |

&#x20;                          v

&#x20;                   FEATURE BRANCH

&#x20;                          |

&#x20;                          v

&#x20;                        COMMIT

&#x20;                          |

&#x20;                          v

&#x20;                       GITHUB





Security:



&#x20;                   .env

&#x20;                    |

&#x20;                    X

&#x20;                    |

&#x20;                  GitHub



&#x20;                   .env.example

&#x20;                    |

&#x20;                    v

&#x20;                  GitHub





The final public project should contain the complete application and documentation while keeping all credentials and secrets private.

