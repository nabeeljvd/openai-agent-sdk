# === ollama_setup.py — Copy this to your projects ===

from openai import AsyncOpenAI
from agents import OpenAIChatCompletionsModel, set_tracing_disabled

# Disable tracing for local models
set_tracing_disabled(True)


def get_ollama_model(
    model_name: str = "llama3.2:3b", base_url: str = "http://localhost:11434/v1"
):
    """Create an Ollama-backed model for the Agents SDK.

    Args:
        model_name: Ollama model name (must be pulled first)
        base_url: Ollama server URL

    Returns:
        OpenAIChatCompletionsModel ready to use with Agent(model=...)
    """
    client = AsyncOpenAI(base_url=base_url, api_key="ollama")
    return OpenAIChatCompletionsModel(model=model_name, openai_client=client)


# Usage:
# from ollama_setup import get_ollama_model
# agent = Agent(name="My Agent", instructions="...", model=get_ollama_model())
# agent = Agent(name="My Agent", instructions="...", model=get_ollama_model("llama3.1:8b"))

print("ollama_setup module ready")
