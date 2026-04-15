from langchain_groq import ChatGroq
from prompts.extract_prompt import extract_prompt


llm = ChatGroq(model="llama-3.1-8b-instant",timeout=30 )

extraction_chain = extract_prompt | llm