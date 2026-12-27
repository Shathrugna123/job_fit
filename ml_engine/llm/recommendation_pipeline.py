from ml_engine.llm.recommendation_engine import (
    generate_skill_recommendations
)

from ml_engine.llm.llm_client import OpenRouterClient


def generate_learning_recommendations(skill_gap_results):

    # Step 1: Generate recommendations using Python
    recommendations = generate_skill_recommendations(
        skill_gap_results
    )

    # Step 2: Prepare prompt for LLM
    prompt = f"""
You are JobFit AI, a technical career learning assistant.

Generate practical learning recommendations for the candidate.

PYTHON-GENERATED RECOMMENDATIONS:
{recommendations}

TASK:
For each missing skill:
1. Explain what the skill is used for.
2. Explain why it matters for this job.
3. Suggest practical topics to learn.
4. Suggest one hands-on exercise.
5. Suggest one small project to demonstrate the skill.

RULES:
- Treat Python's skill list and priority assignments as authoritative.
- Do not add or remove skills.
- Do not change priority assignments.
- Do not claim the candidate has experience that was not provided.
- Keep recommendations beginner-friendly and practical.
- Focus on skills relevant to the supplied job description.
- Return clear, structured JSON.
- Do not use Markdown code fences.

Return JSON with this structure:

{{
    "learning_recommendations": [
        {{
            "skill": "Skill name",
            "priority": "High or Medium",
            "purpose": "What the skill is used for",
            "job_relevance": "Why it matters for this job",
            "topics_to_learn": [],
            "practical_exercise": "One exercise",
            "mini_project": "One small project"
        }}
    ]
}}
"""

    # Step 3: Generate LLM response
    client = OpenRouterClient()

    explanation = client.generate_response(prompt)

    # Step 4: Return both Python and LLM results
    return {
        "python_recommendations": recommendations,
        "llm_learning_recommendations": explanation
    }
