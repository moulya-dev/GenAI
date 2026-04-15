from langchain_core.prompts import PromptTemplate

match_prompt = PromptTemplate(
    input_variables=["extracted_data", "job_description"],
    template="""
Compare candidate and job skills.

Return ONLY valid JSON.

STRICT RULES:
- Output MUST start with {{
- Output MUST end with }}
- No explanation
- No extra text
- Only match skills present in job description
- Ignore unrelated skills

Format:
{{
  "matched_skills": [],
  "missing_skills": []
}}

Candidate:
{extracted_data}

Job:
{job_description}
"""
)