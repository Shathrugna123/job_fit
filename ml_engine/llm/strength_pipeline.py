from ml_engine.llm.strength_analyzer import (
    analyze_strengths_weaknesses
)

from ml_engine.llm.llm_client import OpenRouterClient


def generate_strength_analysis(resume_data, jd_data):

    # Step 1: Analyze evidence using Python
    analysis = analyze_strengths_weaknesses(
        resume_data,
        jd_data
    )

    # Step 2: Prepare the LLM prompt
    prompt = f"""
You are JobFit AI, a recruitment analysis assistant.

Analyze the candidate's strengths and weaknesses.

JOB TITLE:
{jd_data.get("job_info", {}).get("title", "Not provided")}

PYTHON ANALYSIS:
{analysis}

TASK:
1. Explain each identified strength.
2. Explain each identified weakness.
3. Explain why the evidence matters for the job.
4. Suggest practical improvements.
5. Do not invent candidate qualifications or experience.

IMPORTANT RULES:
- Treat the Python analysis as authoritative.
- Do not add or remove strengths or weaknesses.
- Missing resume information does not prove lack of ability.
- Do not make final hiring decisions.
- Use clear, professional language.
- Return a concise explanation.
"""

    # Step 3: Generate LLM explanation
    client = OpenRouterClient()

    explanation = client.generate_response(prompt)

    # Step 4: Return combined results
    return {
        "evidence_analysis": analysis,
        "llm_explanation": explanation
    }
