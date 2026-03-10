from litellm import completion

response = completion(
    model="ollama/llama3.2:latest",
    messages=[{"role": "user", "content": "what is square root of 16?"}],
    api_base="http://localhost:11434",
)

print(response)

