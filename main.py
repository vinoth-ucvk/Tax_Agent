from langsmith import traceable
from dotenv import load_dotenv

from agent import agent

load_dotenv()

@traceable(name="Tax Agent Request")
def ask_agent(inputs):

    query = inputs["question"]

    response = agent.invoke(
        {
            "messages": [
                ("user", query)
            ]
        }
    )

    return {
        "answer":
            response["messages"][-1].content
    }


"""while True:

    query = input("\nYou: ")

    if query.lower() == "exit":
        break

    answer = ask_agent(query)

    print("\nAgent:", answer)"""