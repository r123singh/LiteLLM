import os
from typing_extensions import Annotated
import autogen
from dotenv import load_dotenv

load_dotenv()

config_list_claude = [
    {
        "model": "claude-3-5-sonnet-20240620",
        "api_key": os.getenv("ANTHROPIC_API_KEY"),
        "api_type": "anthropic",
    },
]

assistant = autogen.AssistantAgent(
    "assistant",
    llm_config = {
        "config_list": config_list_claude,
    },
)

user_proxy = autogen.UserProxyAgent(
    "user_proxy",
    human_input_mode="NEVER",
    is_termination_msg = lambda x: x.get("content", "").strip().endswith("TERMINATE"),
    max_consecutive_auto_reply=1,
)

# result = user_proxy.initiate_chat(assistant, message="Write a python code to print 'Hello, World!'")
# print(result)

@user_proxy.register_for_execution()
@assistant.register_for_llm(
    name="get_weather",
    description="Get the current weather in a given city",
)
def preprocess(location: Annotated[str, "The city and state, e.g. San Francisco, CA"]) -> str:
    return "Absolutely cloudy and rainy"

user_proxy.initiate_chat(
    assistant,
    message="What is the weather in San Francisco, CA?",
)







