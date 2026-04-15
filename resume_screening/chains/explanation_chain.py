from langchain_groq import ChatGroq
from prompts.explain_prompt import explain_prompt

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    timeout=30   
)

explanation_chain = explain_prompt | llm



