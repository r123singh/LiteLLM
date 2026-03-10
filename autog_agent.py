from autogen.agentchat import ConversableAgent, UserProxyAgent
import os
from dotenv import load_dotenv

load_dotenv()

openai_config_list = [
    {
        "model": "gpt-4o-mini",
        "api_key": os.getenv("OPENAI_API_KEY"),
    },
]

anthropic_config_list = [
    {
        "model": "claude-3-5-sonnet-20240620",
        "api_key": os.getenv("ANTHROPIC_API_KEY"),
        "api_type": "anthropic",
    },
]

SYSTEM_PROMPT = """You are a knowledgeable and helpful assistant that answers questions from your supervisor."""

agent = ConversableAgent(
    name="agent",
    system_message=SYSTEM_PROMPT,
    human_input_mode="NEVER",
    llm_config = {
        "config_list": anthropic_config_list,
        "timeout": 120,
        "temperature": 0.5,
    },
)

user = UserProxyAgent(
    name="supervisor",
    human_input_mode="ALWAYS",
   is_termination_msg=lambda x: x.get("content", "").strip().endswith("TERMINATE"),
)

# chat = user.initiate_chat(
#   agent,
#   message="2+2 is how much",
#   clear_history=False,
#   is_termination_msg=lambda x: x.get("content", "").strip().endswith("TERMINATE"),
# )

result = user.initiate_chat(agent)
print(result)


