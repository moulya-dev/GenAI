from langchain_core.prompts import PromptTemplate

score_prompt = PromptTemplate(
    input_variables=["match_data"],
    template="""
Calculate a final score between 0 and 100.

Rules:
- Count number of missing skills
- Each missing skill reduces 15 points
- Start from 100
- Minimum score = 0
- You MUST calculate the final number yourself

STRICT RULES:
- Return ONLY a number inside JSON
- Do NOT return formula
- Do NOT return code
- Do NOT explain

Correct format:
{{
  "score": 40
}}

Wrong format (DO NOT DO THIS):
{{
  "score": 100 - something
}}

Match Data:
{match_data}
"""
)