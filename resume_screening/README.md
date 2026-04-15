# AI Resume Screening System

## Project Overview
This project is an AI-based Resume Screening System that evaluates candidates against a given Job Description. It extracts relevant information from resumes, compares it with job requirements, assigns a score, and generates an explanation.

---

## Problem Statement
Build an AI tool for recruiters:

Input: Resume + Job Description  
Process: Skill Extraction → Matching → Scoring  
Output: Fit Score (0–100) + Explanation  

---

## Pipeline Architecture

Resume → Extraction → Matching → Scoring → Explanation

---

## Features

- Skill extraction (skills, tools, experience)
- Matching logic (matched and missing skills)
- Scoring system (0–100)
- Explanation generation
- Modular design using LangChain
- LangSmith tracing for monitoring and debugging

---

## Tech Stack

- Python
- LangChain
- Groq API (LLaMA models)
- LangSmith

---

## Project Structure

```
resume_screening/
│
├── prompts/
│   ├── extract_prompt.py
│   ├── match_prompt.py
│   ├── score_prompt.py
│   └── explain_prompt.py
│
├── chains/
│   ├── extraction_chain.py
│   ├── matching_chain.py
│   ├── scoring_chain.py
│   └── explanation_chain.py
│
├── data/
│   ├── resumes.py
│   └── job_description.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <your-repository-link>
cd resume_screening
```

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Create `.env` File

```env
GROQ_API_KEY=your_groq_api_key
LANGCHAIN_API_KEY=your_langsmith_api_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=resume-screening
```

---

### 4. Run the Project

```bash
python main.py
```

---

## Sample Output

```
===== Strong Candidate =====
Score: 100

===== Average Candidate =====
Score: 40

===== Weak Candidate =====
Score: 0
```

---

## LangSmith Tracing

LangSmith is used to:
- Track each pipeline step
- View inputs and outputs
- Debug errors
- Monitor latency and token usage

---

## Debugging

Issues addressed:
- Invalid JSON outputs from LLM
- Incorrect scoring from LLM
- Inconsistent outputs

Solutions:
- JSON extraction using regex
- Safe JSON parsing
- Python-based scoring logic

---

## Conclusion

The system successfully automates resume screening using AI and provides interpretable results with tracing support.

---

## Author

P Moulya
