import asyncio
from openai import AsyncOpenAI
from agents import Agent, Runner, OpenAIChatCompletionsModel
from agents.tracing import set_tracing_disabled

set_tracing_disabled(True)

local_model = OpenAIChatCompletionsModel(
    model="llama3.2:3b",
    openai_client=AsyncOpenAI(base_url="http://localhost:11434/v1", api_key="ollama"),
)

agent = Agent(
    name="Assistant", instructions="You are a helpful assistant", model=local_model
)


async def main():
    query = "Who built badshahi masjid in lahore pakistan"
    result = await Runner.run(agent, query)
    print(result.final_output)


asyncio.run(main())
