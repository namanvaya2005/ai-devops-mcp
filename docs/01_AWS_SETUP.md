\# AWS Setup and Configuration



\## 1. Purpose



The AWS layer is the infrastructure foundation of the NeauraBuild AI DevOps project.



The AI agent does not directly modify AWS infrastructure.



The project uses AWS APIs in a controlled, read-only manner to collect infrastructure information that can then be analyzed by the AI.



\---



\# 2. AWS Region



The project uses:



&#x20;   ap-south-1



AWS Region:



&#x20;   Asia Pacific (Mumbai)



This was intentionally kept in the Mumbai region throughout the project.



The region is configured through:



&#x20;   AWS\_DEFAULT\_REGION=ap-south-1



The reason for explicitly setting the region is to ensure that the MCP server and AWS SDK consistently query the intended AWS environment.



\---



\# 3. AWS CLI Profile



The project uses a dedicated AWS CLI profile:



&#x20;   neaura-mcp



The application configuration uses:



&#x20;   AWS\_PROFILE=neaura-mcp



This allows the project to use the AWS credentials associated with the named profile rather than relying on the default AWS profile.



\---



\# 4. AWS Credential Location



During testing, AWS confirmed that credentials were being discovered from the local AWS credentials configuration.



The project output showed:



&#x20;   Found credentials in shared credentials.py



and:



&#x20;   \~/.aws/credentials



On Windows, the AWS CLI normally maintains the credentials under the user's AWS configuration directory.



The important principle is:



DO NOT put AWS access keys directly inside Python source code.



Instead, use AWS profiles, environment variables, IAM roles, or another secure credential mechanism.



\---



\# 5. Verify AWS Identity



A useful command for checking which AWS identity is currently being used is:



&#x20;   aws sts get-caller-identity



This is an important troubleshooting command.



It allows us to verify:



\- AWS account

\- IAM identity

\- Current credentials



Before allowing the AI agent to access AWS, the AWS identity should be verified.



\---



\# 6. AWS Profile Verification



The project uses the profile:



&#x20;   neaura-mcp



The profile can be tested using:



&#x20;   aws sts get-caller-identity --profile neaura-mcp



This confirms that the named profile is able to authenticate with AWS.



\---



\# 7. AWS Services Used



The project interacts with the following AWS services.



\## Amazon EC2



Used for:



\- Listing EC2 instances

\- Checking instance state

\- Checking instance type

\- Checking private IP information

\- Checking public IP information



The MCP tool is:



&#x20;   list\_ec2\_instances



\---



\## Amazon CloudWatch



Used for infrastructure monitoring.



The project can retrieve:



\- Metrics

\- Alarms

\- Monitoring information



MCP tools:



&#x20;   get\_cloudwatch\_metrics



&#x20;   get\_cloudwatch\_alarms



CloudWatch is important because infrastructure health cannot be determined only by whether an EC2 instance is running.



\---



\## AWS CloudTrail



Used for API activity and auditing.



MCP tool:



&#x20;   get\_cloudtrail\_events



CloudTrail allows the AI agent to analyze recent AWS API activity.



For example, it can help identify:



\- Which operations occurred

\- Which AWS service was accessed

\- Which identity performed the operation

\- Whether unusual activity needs investigation



\---



\## AWS Health



Used to obtain AWS service health information.



MCP tool:



&#x20;   get\_aws\_health\_summary



This provides another layer of information when performing an overall AWS health check.



\---



\## AWS Cost Management



Used to obtain cost information.



MCP tool:



&#x20;   get\_aws\_cost\_summary



The project used this capability to analyze recent AWS costs.



\---



\# 8. AWS Read-Only Architecture



The intended permission model is:



&#x20;   AI Agent

&#x20;       |

&#x20;       v

&#x20;   MCP Server

&#x20;       |

&#x20;       v

&#x20;   AWS Credentials

&#x20;       |

&#x20;       v

&#x20;   IAM Permissions

&#x20;       |

&#x20;       v

&#x20;   AWS APIs



The credentials used by the project should only have the permissions required to inspect infrastructure.



The AI agent should NOT have permissions to:



\- Terminate EC2 instances

\- Stop EC2 instances

\- Start EC2 instances

\- Create EC2 instances

\- Modify security groups

\- Delete AWS resources

\- Modify IAM policies

\- Create users

\- Delete users



The goal is infrastructure observation and analysis, not infrastructure modification.



\---



\# 9. IAM Policy



A custom IAM policy was created/updated for the MCP read-only integration.



The project also contains:



&#x20;   bedrock-policy.json



and:



&#x20;   cost-policy.json



These files were used during the AWS configuration process.



The policy should follow the principle of least privilege.



Only permissions required by the project's AWS inspection tools should be granted.



\---



\# 10. Why Read-Only Access?



The project is an AI-powered DevOps monitoring system.



The AI is allowed to answer questions such as:



&#x20;   "Show me all EC2 instances."



&#x20;   "Check my CloudWatch alarms."



&#x20;   "Perform a complete AWS health check."



It should not be allowed to execute dangerous infrastructure changes.



This reduces the risk of an AI-generated mistake causing infrastructure damage.



The architecture therefore separates:



OBSERVATION



from



MODIFICATION.



\---



\# 11. AWS Cost Explorer



Cost Explorer was investigated during the project so that the AI agent could provide AWS cost information.



AWS Cost Management initially displayed a message indicating that cost and usage data needed time to become available.



The project subsequently added cost-related permissions and implemented:



&#x20;   get\_aws\_cost\_summary



The AI agent can therefore use the cost information as one component of an overall AWS health assessment.



Important:



The cost information retrieved by the project should be treated as observed AWS billing data for the requested period.



Do not assume that a $0 result means the AWS account will always have zero cost.



\---



\# 12. Amazon Bedrock



Amazon Bedrock was initially investigated as the AI model provider.



The project tested Bedrock access and model availability.



The Bedrock API eventually returned:



&#x20;   ThrottlingException



with:



&#x20;   Too many tokens per day, please wait before trying again.



This was treated as a Bedrock quota/token limitation rather than an MCP or AWS infrastructure failure.



Because of this limitation, the project moved the AI reasoning layer to the company's Anthropic API.



\---



\# 13. Current AI Provider



The current AI provider is:



&#x20;   Anthropic API



Current model used by the project:



&#x20;   claude-haiku-4-5



The API key is stored in:



&#x20;   .env



The .env file must NEVER be committed to GitHub.



\---



\# 14. Anthropic API vs AWS



There are two separate systems involved.



AWS:



&#x20;   EC2

&#x20;   CloudWatch

&#x20;   CloudTrail

&#x20;   AWS Health

&#x20;   Cost Management



Anthropic:



&#x20;   Claude API

&#x20;   API credits

&#x20;   API token usage



Anthropic API credits are separate from AWS billing.



Therefore:



AWS cost



is NOT the same as



Anthropic API cost.



\---



\# 15. Anthropic Credit Limitation



During development, the Anthropic API eventually returned:



&#x20;   Your credit balance is too low to access the Anthropic API.



This indicates that the Anthropic account associated with the API key does not currently have sufficient API credit for additional requests.



This is separate from the AWS MCP connection.



The MCP tools were successfully loaded before this error occurred.



Therefore the architecture was functioning correctly up to the AI inference stage.



\---



\# 16. AWS Infrastructure Observed During Testing



During the health checks performed during development, the AWS environment contained two EC2 instances.



Both were:



&#x20;   t3.micro



Both were:



&#x20;   running



The environment was located in:



&#x20;   ap-south-1



The project also detected CloudWatch alarms, CloudTrail activity, and cost information during the health-check tests.



The exact infrastructure values should NOT be hardcoded into the public version of the project.



\---



\# 17. Public IP Security Observation



During health analysis, both EC2 instances were observed with public IP addresses.



A public IP increases the potential attack surface.



The AI health analysis therefore recommended reviewing:



\- Security group inbound rules

\- Required exposed ports

\- Source IP restrictions

\- Whether public exposure is actually necessary



The AI should report this as an observation/recommendation rather than automatically changing the security group.



\---



\# 18. Root Account Activity Observation



During CloudTrail analysis, root-account API activity related to AWS/Bedrock operations was observed.



This was identified as a security concern because routine infrastructure operations should generally use appropriate IAM identities rather than the AWS root account.



The recommended investigation includes:



\- Reviewing the CloudTrail events

\- Confirming whether the activity was authorized

\- Ensuring root MFA is enabled

\- Using IAM roles/users for normal operations

\- Applying least-privilege permissions



IMPORTANT:



Finding root activity does not automatically mean that the account was compromised.



The event must be investigated and correlated with the actual activity.



\---



\# 19. AWS Health Check Logic



A complete AWS health check combines multiple sources.



Conceptually:



&#x20;   EC2

&#x20;     |

&#x20;     +----> Compute health

&#x20;     |

&#x20;   CloudWatch

&#x20;     |

&#x20;     +----> Monitoring health

&#x20;     |

&#x20;   CloudTrail

&#x20;     |

&#x20;     +----> Security/activity analysis

&#x20;     |

&#x20;   AWS Health

&#x20;     |

&#x20;     +----> AWS service health

&#x20;     |

&#x20;   Cost

&#x20;     |

&#x20;     +----> Financial health

&#x20;     |

&#x20;     v

&#x20;   AI DevOps Analysis



The AI combines these observations into a single DevOps-oriented report.



\---



\# 20. Important AWS Commands Used



Check AWS CLI version:



&#x20;   aws --version



Check AWS identity:



&#x20;   aws sts get-caller-identity



Check a specific profile:



&#x20;   aws sts get-caller-identity --profile neaura-mcp



List EC2 instances:



&#x20;   aws ec2 describe-instances --profile neaura-mcp --region ap-south-1



The exact commands available depend on the IAM permissions associated with the profile.



\---



\# 21. Environment Variables



The project uses:



&#x20;   AWS\_PROFILE=neaura-mcp



&#x20;   AWS\_DEFAULT\_REGION=ap-south-1



and:



&#x20;   ANTHROPIC\_API\_KEY=<private>



The Anthropic key must never be written into source code.



\---



\# 22. Security Rules for the Project



NEVER commit:



&#x20;   .env



&#x20;   AWS access keys



&#x20;   AWS secret keys



&#x20;   Anthropic API keys



&#x20;   Company credentials



&#x20;   Private infrastructure information



&#x20;   Production secrets



Use:



&#x20;   .gitignore



to prevent sensitive local files from being committed.



\---



\# 23. AWS Layer Summary



The AWS portion of the project provides the infrastructure data.



The basic flow is:



&#x20;   AWS

&#x20;     |

&#x20;     v

&#x20;   AWS APIs

&#x20;     |

&#x20;     v

&#x20;   MCP Server

&#x20;     |

&#x20;     v

&#x20;   MCP Tools

&#x20;     |

&#x20;     v

&#x20;   AI Agent

&#x20;     |

&#x20;     v

&#x20;   DevOps Report



The AWS layer is responsible for collecting facts.



The AI layer is responsible for interpreting those facts.



This separation is a key design principle of the project.

