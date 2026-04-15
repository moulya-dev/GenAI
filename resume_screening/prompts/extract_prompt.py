from langchain_core.prompts import PromptTemplate

extract_prompt = PromptTemplate(
    input_variables=["resume"],
    template="""
Extract the following from the resume:

- skills (list)
- tools (list)
- experience (number)

Rules:
- Do NOT assume anything
- Return ONLY valid JSON
- No explanation

Format:
{{
  "skills": [],
  "tools": [],
  "experience": number
}}

Resume:
{resume}
"""
)