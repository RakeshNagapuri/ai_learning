import os

from dotenv import load_dotenv

from langchain_core.messages import(
    HumanMessage,
    AIMessage
)

from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder 
)

from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile",
    temperature=0
)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a friendly AI assistant."
        ),

        MessagesPlaceholder("history"),

        (
            "human",
            "{question}"
        )
    ]
)

chain = prompt | llm

history = [
    HumanMessage(content="My name is Rakesh."),
    AIMessage(content="Hello Rakesh! Nice to meet you.")
]
response = chain.invoke(
    
    {
        "history": history,
        "question": "What is my name?"
    }
)
print(response.content)

response = chain.invoke(
    
    {
        "history": history,
        "question": "What is your name?"
    }
)
print(response.content)

response = chain.invoke(
    
    {
        "history": history,
        "question": "What is the name of president of India?"
    }
)
print(response.content)