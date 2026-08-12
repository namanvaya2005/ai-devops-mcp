from langchain_anthropic import ChatAnthropic

llm = ChatAnthropic(
    model="claude-haiku-4-5",
    temperature=0,
    max_tokens=500,
)

response = llm.invoke(
    "Explain what AWS CloudWatch is in 3 sentences."
)

print("\nCLAUDE RESPONSE:\n")
print(response.content)