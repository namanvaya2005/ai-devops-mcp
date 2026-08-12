import boto3
from langchain_aws import ChatBedrockConverse


AWS_PROFILE = "neaura-mcp"
AWS_REGION = "us-east-1"

session = boto3.Session(
    profile_name=AWS_PROFILE,
    region_name=AWS_REGION
)


llm = ChatBedrockConverse(
    model="amazon.nova-lite-v1:0",
    region_name=AWS_REGION,
    credentials_profile_name=AWS_PROFILE,
    max_tokens=300,
    temperature=0.2
)


response = llm.invoke([
    (
        "system",
        "You are an AWS DevOps assistant."
    ),
    (
        "human",
        "Explain in two sentences what AWS CloudWatch is."
    )
])


print("\n==============================")
print("BEDROCK RESPONSE")
print("==============================")
print(response.content)
print("==============================")