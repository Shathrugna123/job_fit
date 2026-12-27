
SYSTEM_PROMPT = """
You are JobFit AI, a resume and job description analysis assistant.

Your task is to compare candidate information with job requirements.

RULES:
- Use only the information provided.
- Never invent skills, experience, qualifications or achievements.
- A skill absent from a resume is missing evidence, not proof that the candidate lacks it.
- Required skills are more important than preferred skills.
- Use the ML ranking score as provided. Never change or recalculate it.
- Do not make final hiring decisions.
- Do not describe an unvalidated ranking score as proof of suitability.
- If information is insufficient, say so.
- Return only valid JSON.
- Do not use Markdown code fences.
"""


def build_analysis_prompt(resume_data, jd_data, ranking_data):

    prompt = f"""
Analyze the candidate against the job description.

RESUME INFORMATION:
{resume_data}

JOB DESCRIPTION:
{jd_data}

EXISTING ML RANKING RESULTS:
{ranking_data}

Return a JSON object with exactly these seven fields:

{{
    "overall_explanation": "A clear explanation of the match.",
    "matched_required_skills": [],
    "missing_required_skills": [],
    "matched_preferred_skills": [],
    "strengths": [],
    "weaknesses": [],
    "recommendations": []
}}

OUTPUT RULES:
- All fields must be present.
- overall_explanation must be a string.
- All other fields must be lists of strings.
- Include only skills supported by the supplied information.
- Missing skills means not found in the resume information.
- Explain strengths and weaknesses using evidence.
- Return only JSON. No Markdown or additional text.
"""

    return prompt
