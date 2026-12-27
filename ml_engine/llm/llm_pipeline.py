from ml_engine.llm.skill_gap_analyzer import (
    analyze_skill_gaps
)
from ml_engine.llm.strength_analyzer import (
    analyze_strengths_weaknesses
)
from ml_engine.llm.recommendation_engine import (
    generate_skill_recommendations
)
from ml_engine.llm.llm_client import OpenRouterClient
from ml_engine.llm.structured_output import (
    parse_llm_json,
    validate_combined_llm_output
)


def analyze_candidate(resume_data, jd_data, ranking_data):

    skill_gaps = analyze_skill_gaps(resume_data, jd_data)

    evidence_analysis = analyze_strengths_weaknesses(
        resume_data,
        jd_data
    )

    learning_priorities = generate_skill_recommendations(
        skill_gaps
    )

    # Exclude candidate-identifying information.
    resume_context = {
        "skills": resume_data.get("skills", []),
        "education": resume_data.get("education", []),
        "experience": resume_data.get("experience", []),
        "projects": resume_data.get("projects", []),
        "certifications": resume_data.get("certifications", [])
    }

    # Send only approved numerical ranking fields to the LLM.
    allowed_ranking_fields = [
        "tfidf_score",
        "bm25_score",
        "semantic_score",
        "transformer_score",
        "bert_score",
        "normalized_tfidf_score",
        "normalized_bm25_score",
        "normalized_semantic_score",
        "normalized_transformer_score",
        "normalized_bert_score",
        "hybrid_score"
    ]

    ranking_context = {
        key: ranking_data[key]
        for key in allowed_ranking_fields
        if key in ranking_data
    }

    prompt = f"""
You are JobFit AI, a resume and job description analysis assistant.
Analyze the candidate using only the supplied evidence.

RESUME INFORMATION:
{resume_context}

JOB DESCRIPTION:
{jd_data}

EXISTING ML RANKING:
{ranking_context}

PYTHON SKILL GAP RESULTS:
{skill_gaps}

PYTHON STRENGTH AND WEAKNESS RESULTS:
{evidence_analysis}

PYTHON LEARNING PRIORITIES:
{learning_priorities}

TASK:
1. Write an overall explanation of the candidate's evidence against the job.
2. Explain the identified skill gaps.
3. Explain the identified strengths and weaknesses.
4. Generate practical learning recommendations for each missing skill.

STRICT RULES:
- Python-generated skill gaps are authoritative.
- Python-generated strengths and weaknesses are authoritative.
- Do not add, remove or change recommendation skills.
- Do not change recommendation priorities.
- Do not invent qualifications, experience, deployments or achievements.
- A project name does not prove that it was deployed or commercially used.
- Missing resume information is not proof of missing ability.
- Do not describe the ML ranking score as a hiring probability.
- Do not make a final hiring decision.
- Use only the supplied evidence.
- Return valid JSON only.
- Do not use Markdown code fences.

RETURN EXACTLY THIS JSON STRUCTURE:
{{
    "overall_explanation": "...",
    "skill_gap_explanation": "...",
    "strength_explanation": "...",
    "learning_recommendations": [
        {{
            "skill": "...",
            "priority": "...",
            "purpose": "...",
            "job_relevance": "...",
            "topics_to_learn": ["..."],
            "practical_exercise": "...",
            "mini_project": "..."
        }}
    ]
}}
"""

    client = OpenRouterClient()

    raw_response = client.generate_response(prompt)

    llm_result = parse_llm_json(raw_response)

    validate_combined_llm_output(
        llm_result,
        learning_priorities
    )

    return {
        "ranking": ranking_data,
        "skill_gap_analysis": {
            "python_results": skill_gaps,
            "llm_explanation": llm_result["skill_gap_explanation"]
        },
        "strength_analysis": {
            "python_results": evidence_analysis,
            "llm_explanation": llm_result["strength_explanation"]
        },
        "learning_recommendations": {
            "python_results": learning_priorities,
            "llm_results": llm_result["learning_recommendations"]
        },
        "overall_explanation": llm_result["overall_explanation"]
    }
