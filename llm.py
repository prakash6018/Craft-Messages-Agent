# llm.py — Centralised LLM configuration.
# Every module imports its model instance from here so there is a single
# place to change the model, temperature, or provider.

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

# GPT-4o-mini gives a good balance of speed, cost, and quality for this task.
# Swap to "gpt-4o" if you need higher fidelity output.
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)
