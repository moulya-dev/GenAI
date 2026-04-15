from langchain_groq import ChatGroq
from prompts.score_prompt import score_prompt

llm = ChatGroq(model="llama-3.1-8b-instant",timeout=30 )

scoring_chain = score_prompt | llm