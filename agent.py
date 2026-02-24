# agent.py

from langchain.agents import create_agent
from model import load_model
from tools import calculator


def create_my_agent():
    model = load_model()

    agent = create_agent(
        model=model,
        tools=[calculator],
        system_prompt="You are an AI assistant."
    )

    return agent