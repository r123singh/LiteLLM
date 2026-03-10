# lite_llm

A minimal Python playground to test, compare, and prototype against multiple Large Language Models (LLMs) via simple code examples. This repo provides lightweight demos for OpenAI GPT, Anthropic Claude, Gemini, and Ollama LLMs. Supports both conversational and function-calling scenarios using the [Autogen](https://github.com/microsoft/autogen) ecosystem and compatible wrappers.

---

## Features

- 🔑 Plug-and-play: Use `.env` for all your API keys.
- ⚡️ Fast switching between OpenAI, Anthropic (Claude), Gemini, and Ollama models.
- 🧩 Example scripts for:
  - Direct chat completions (`autogen-chatcompletion.py`)
  - Conversable Agents with system prompts (`autog_agent.py`)
  - Function/tool calling with custom functions (`autogen-tools.py`)
- 🗄 Minimal dependencies, easy to audit/modify.
- 🤖 Well-suited for quick LLM prototyping and API integrations.

---

## Getting Started

### 1. Clone and install

```bash
git clone <this-repo-url>
cd lite_llm
python -m venv myenv
source myenv/bin/activate  # On Windows: myenv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure your API Keys

Update the `.env` file:

```
OPENAI_API_KEY=your-openai-key
ANTHROPIC_API_KEY=your-anthropic-key
GEMINI_API_KEY=your-gemini-key
# (Optional) Add more as needed
```

> **Note:** DO NOT commit your `.env` with real keys to GitHub.

---

## Example Scripts

### 1. autogen-chatcompletion.py

- Interacts directly with LLM chat models (OpenAI, Gemini, Ollama).
- Example usage of message sequence and switching models.

### 2. autog_agent.py

- Demonstrates the `ConversableAgent` and `UserProxyAgent` chat pattern.
- Simple assistant and supervisor dialog with system prompt.

### 3. autogen-tools.py

- Shows function-calling/callable tool registration for LLMs.
- Registers a weather function and auto-calls it from user prompts.

---

## How To Use

Edit the example scripts to fit your use case, or run them directly:

```bash
python autogen-chatcompletion.py
python autog_agent.py
python autogen-tools.py
```

All scripts assume environment variables are already loaded from `.env`.

---

## Requirements

- `python>=3.8`
- [autogen](https://github.com/microsoft/autogen)
- [python-dotenv](https://pypi.org/project/python-dotenv/)
- (If using Ollama): [Ollama](https://ollama.com)

Install requirements (should be in `requirements.txt`):

```
autogen
python-dotenv
# ...plus LLM-specific client dependencies if needed
```

---

## About

- Experiment and learn how conversational LLM backends work with simple, reproducible scenarios.
- Ideal for research, tinkering, pairwise model evaluation, and workflow tool demos.

---

## Project Status

Minimal, for demonstration; feel free to extend for production and contribute improvements!

---

## License

MIT
