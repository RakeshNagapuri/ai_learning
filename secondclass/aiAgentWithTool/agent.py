import os

from dotenv import load_dotenv

from langchain_core.messages import (
    HumanMessage,
    SystemMessage,
    ToolMessage
)

from langchain_core.tools import tool
from langchain_groq import ChatGroq

load_dotenv()

# ----------------------------
# Create LLM
# ----------------------------

llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile",
    temperature=0
)

# ----------------------------
# Product Database
# ----------------------------

PRICES = {
    "shoes": 799,
    "hat": 399,
    "bag": 1420,
    "shorts": 1299,
    "pants": 1699
}

# ----------------------------
# Tool
# ----------------------------

@tool
def get_price(item: str) -> str:
    """Returns the price of an item available in the shop."""

    price = PRICES.get(item.lower())

    if price is None:
        return f"Sorry, {item} is not available."

    return f"The price of {item} is ₹{price}."


# ----------------------------
# Bind Tool
# ----------------------------

llm_with_tools = llm.bind_tools([get_price])


# ----------------------------
# Agent Function
# ----------------------------

def agent(user_message: str):

    messages = [
        SystemMessage(
            content="""
You are a friendly shopping assistant.

You help customers in a clothing store.

Rules:
- Be polite and friendly.
- Greet users naturally.
- Answer normal questions yourself.
- Use the price lookup tool ONLY if the user asks for the price of a product.
- Never mention tool names, functions or internal implementation.
- After receiving a tool result, answer naturally.
"""
        ),
        HumanMessage(content=user_message)
    ]

    # First LLM call
    response = llm_with_tools.invoke(messages)

    # No tool needed
    if not response.tool_calls:
        return response.content

    # Tool required
    messages.append(response)

    for tool_call in response.tool_calls:

        tool_result = get_price.invoke(tool_call["args"])

        messages.append(
            ToolMessage(
                content=tool_result,
                tool_call_id=tool_call["id"]
            )
        )

    # Final LLM call after tool execution
    final_response = llm_with_tools.invoke(messages)

    return final_response.content


# ----------------------------
# Terminal Chat
# ----------------------------

if __name__ == "__main__":

    print("🛍️ Shopping Assistant")
    print("Type 'exit' to quit.\n")

    while True:

        question = input("You: ")

        if question.lower() == "exit":
            break

        answer = agent(question)

        print(f"\nAssistant: {answer}\n")