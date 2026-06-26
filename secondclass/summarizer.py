import os

from dotenv import load_dotenv

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

from scraper import fetch_website_content

load_dotenv() # Load environment variables from .env file

#create Groq LLM instance
llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile",
    temperature=0.3
)

#Prompt template for summarization

prompt = ChatPromptTemplate.from_template("""
                                          You are an expert technical writer. Summarize the following website.
                                          Requirements:
                                          - Around 200 words
                                          - Easy to understand
                                          - Highlight key points
                                          Website:
                                          {website}
                                          """)

# Output Parser
parser = StrOutputParser()
# Create the chain
chain = prompt | llm | parser

def summarize(url:str)-> str:
    website = fetch_website_content(url)

    return chain.invoke({
        "website": website
    })

if __name__ == "__main__":
    url = input("Enter Website URL: ")

    print("\nFetching website...\n")

    summary = summarize(url)

    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(summary)