from autogen_core.models import UserMessage,AssistantMessage
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_ext.models.ollama import OllamaChatCompletionClient
import os
from dotenv import load_dotenv
import asyncio

load_dotenv()

model_client = OpenAIChatCompletionClient(
    model="gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
)

# Send a message to the model and wait for the response
messages = [
    UserMessage(content="session is a array of user and agent messages. How do we bring in the reply for a specific message that was sent earlier is the issue", source="user"),
    AssistantMessage(content="By intercepting with the earlier session storage or update time, ", source="assistant"),
    UserMessage(content="How will that work?", source="user"),
]

# response = asyncio.run(model_client.create(messages=messages))
# print(response.content)

ollama_model_client = OllamaChatCompletionClient(model="llama3.2:latest")
# response = asyncio.run(ollama_model_client.create(messages=messages))
# print(response.content)

gemini_model_client = OpenAIChatCompletionClient(
    model="gemini-1.5-flash-8b",
    api_key=os.getenv("GEMINI_API_KEY"),
)
response = asyncio.run(gemini_model_client.create(messages=messages))
print(response.content)






