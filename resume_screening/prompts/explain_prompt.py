from langchain_core.prompts import PromptTemplate

explain_prompt = PromptTemplate(
    input_variables=["score", "match_data"],
    template="""
Explain the score clearly in 2-3 sentences.

Rules:
- Be confident
- Mention matched and missing skills
- No vague statements
- No JSON or code

Score:
{score}

Match Data:
{match_data}
"""
)