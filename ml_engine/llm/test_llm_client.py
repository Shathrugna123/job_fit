from ml_engine.llm.llm_client import OpenRouterClient


client = OpenRouterClient()

response = client.generate_response(
    "Explain what a resume is in two simple sentences."
)

print("\nLLM RESPONSE:")
print(response)