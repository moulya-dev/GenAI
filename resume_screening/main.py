from dotenv import load_dotenv
load_dotenv()

from chains.extraction_chain import extraction_chain
from chains.matching_chain import matching_chain
from chains.explanation_chain import explanation_chain

from data.resumes import strong_resume, average_resume, weak_resume
from data.job_description import job_description

import json
import re


# ---------- Helper Functions ----------

def extract_json(text):
    match = re.search(r'\{.*\}', text, re.DOTALL)
    if match:
        return match.group(0)
    return text


def safe_json_parse(content):
    try:
        return json.loads(content)
    except:
        print("Invalid JSON:\n", content)
        return {}


# ---------- Main Pipeline ----------

def run_pipeline(resume, label):
    print(f"\n===== {label} Candidate =====")

    # Step 1: Extraction
    extracted = extraction_chain.invoke({"resume": resume})
    extracted_json = safe_json_parse(extract_json(extracted.content))

    print("\nExtracted:\n", json.dumps(extracted_json, indent=2))

    # Step 2: Matching
    matched = matching_chain.invoke({
        "extracted_data": extracted.content,
        "job_description": job_description
    })

    matched_json = safe_json_parse(extract_json(matched.content))

    print("\nMatched:\n", json.dumps(matched_json, indent=2))

    # Step 3: Scoring (Python-based — FINAL FIX)
    missing_count = len(matched_json.get("missing_skills", []))
    score_value = max(100 - (missing_count * 15), 0)

    score_json = {"score": score_value}

    print("\nScore:\n", json.dumps(score_json, indent=2))

    # Step 4: Explanation
    explanation = explanation_chain.invoke({
        "score": score_json["score"],   # pass clean number
        "match_data": matched_json      # pass clean JSON
    })

    print("\nExplanation:\n", explanation.content)


# ---------- Run All Candidates ----------

if __name__ == "__main__":
    run_pipeline(strong_resume, "Strong")
    run_pipeline(average_resume, "Average")
    run_pipeline(weak_resume, "Weak")