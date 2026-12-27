from ml_engine.llm.skill_gap_analyzer import analyze_skill_gaps
from ml_engine.llm.llm_client import OpenRouterClient


def generate_skill_gap_analysis(resume_data, jd_data):

    # Step 1: Calculate skill gaps using Python
    skill_gaps = analyze_skill_gaps(
        resume_data,
        jd_data
    )

    # Step 2: Prepare information for the LLM
    prompt = f"""
You are JobFit AI, a resume skill-gap analysis assistant.

Analyze the following skill-gap results.

RESUME SKILLS:
{resume_data.get("skills", [])}

JOB TITLE:
{jd_data.get("job_info", {}).get("title", "Not provided")}

REQUIRED SKILLS:
{jd_data.get("required_skills", [])}

PREFERRED SKILLS:
{jd_data.get("preferred_skills", [])}

PYTHON SKILL GAP RESULTS:
{skill_gaps}

TASK:
1. Explain the candidate's matched required skills.
2. Explain the missing required skills.
3. Explain the preferred skill gaps.
4. Explain the required skill coverage percentage.
5. Recommend practical learning steps for missing skills.

RULES:
- Treat Python's skill-gap results as authoritative.
- Do not add or remove skills from those results.
- Do not invent candidate experience.
- Missing from the resume does not mean the candidate cannot perform that skill.
- Return a clear, concise explanation.
"""

    # Step 3: Generate LLM explanation
    client = OpenRouterClient()

    explanation = client.generate_response(prompt)

    # Step 4: Combine Python results and LLM explanation
    return {
        "skill_gap_results": skill_gaps,
        "llm_explanation": explanation
    }
