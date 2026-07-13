import os

from dotenv import load_dotenv

from langchain_ollama import (
    ChatOllama
)
from langchain.agents import create_agent

from tools import (
    tax_pdf_search,
    tax_calculator
)

load_dotenv()

llm = ChatOllama(
    model="llama3.2"
)

agent = create_agent(
    model=llm,
    tools=[
        tax_pdf_search,
        tax_calculator
    ]
)