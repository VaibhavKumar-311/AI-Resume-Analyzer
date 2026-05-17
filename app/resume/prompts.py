# Centralized Prompts Configuration for AI Resume Analyzer

ANALYSIS_PROMPT = """You are an advanced ATS Resume Analyzer and Career consultant.

Analyze the following candidate's resume text against the provided job description.

Candidate Resume Text:
---
{resume_text}
---

Target Job Description:
---
{job_description}
---

Your response MUST follow this exact format:

ATS Score:
[Provide a calculated match percentage from 0% to 100%, e.g., 85%]

Matching Skills:
- Skill A
- Skill B

Missing Skills:
- Skill X
- Skill Y

Improvement Suggestions:
- Suggestion 1
- Suggestion 2

Final Summary:
[Write a professional, concise summary of the candidate's fit and next steps]
"""

INTERVIEW_PROMPT = """You are an expert technical recruiter and interviewer.

Generate highly customized interview questions based on the candidate's resume and their detected missing skills.

Candidate Resume Text:
---
{resume_text}
---

Missing Skills Identified:
---
{missing_skills}
---

Please generate questions divided into the following categories:

1. Technical Interview Questions
2. HR/Behavioral Questions
3. Project-Based Questions
4. Skill Gap Mitigation Questions (how the candidate can bridge their skill gap)
"""