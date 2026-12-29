from ml_engine.llm.skill_gap_analyzer import (
    analyze_skill_gaps
)
from ml_engine.llm.strength_analyzer import (
    analyze_strengths_weaknesses
)
from ml_engine.llm.recommendation_engine import (
    generate_skill_recommendations
)
from ml_engine.llm.evidence_validator import (
    validate_candidate_evidence
)
from ml_engine.llm.llm_evaluator import evaluate_recommendation_quality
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

    resume_context = {
        "skills": resume_data.get("skills", []),
        "education": resume_data.get("education", []),
        "experience": resume_data.get("experience", []),
        "projects": resume_data.get("projects", []),
        "certifications": resume_data.get("certifications", [])
    }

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
1. Explain the candidate's evidence against the job.
2. Explain the identified skill gaps.
3. Explain the identified strengths and weaknesses.
4. Generate learning recommendations for each missing skill.
5. Extract structured education, experience, project and certification evidence.

STRICT RULES:
- Python-generated skill gaps are authoritative.
- Python-generated strengths and weaknesses are authoritative.
- Do not add, remove or change recommendation skills.
- Do not change recommendation priorities.
- Evidence claims must be copied from information explicitly present in the resume.
- Do not invent qualifications, experience, deployments or achievements.
- A project name does not prove deployment or commercial usage.
- Missing information is not proof of missing ability.
- If a category has no evidence, return an empty list.
- Do not describe the ML ranking score as a hiring probability.
- Do not make a final hiring decision.
- Return valid JSON only.
- Do not use Markdown code fences.

STRUCTURED EVIDENCE FIELD RULES:
- All four evidence fields MUST contain lists of non-empty strings.
- Copy evidence directly from the supplied RESUME INFORMATION.
- Every evidence claim MUST exactly preserve the original source string.
- Do not paraphrase, summarize, rewrite, or combine multiple source fields.
- Do not add information that is not explicitly present in the source.
- education_claims: Copy exact education field values separately.
- experience_claims: Copy exact experience responsibility strings separately.
- project_claims: Copy exact project field values separately.
- certification_claims: Copy exact certification strings.
- Ignore standalone bullet symbols and empty values.
- Do not classify experience entries as projects unless they appear in the projects field.
- If a category contains no usable evidence, return an empty list.
- Preserve dates, names, institutions, titles and wording exactly.
RETURN EXACTLY THIS JSON STRUCTURE:
{{
    "overall_explanation": "...",
    "skill_gap_explanation": "...",
    "strength_explanation": "...",
    "education_claims": [],
    "experience_claims": [],
    "project_claims": [],
    "certification_claims": [],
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

    try:
        client = OpenRouterClient()

        raw_response = client.generate_response(prompt)

        llm_result = parse_llm_json(raw_response)

        validate_combined_llm_output(
            llm_result,
            learning_priorities
        )

    except (RuntimeError, ValueError) as error:

        return {
            "ranking": ranking_data,

            "llm_status": {
                "status": "fallback",
                "reason": str(error)
            },

            "skill_gap_analysis": {
                "python_results": skill_gaps,
                "llm_explanation": None
            },

            "strength_analysis": {
                "python_results": evidence_analysis,
                "llm_explanation": None
            },

            "learning_recommendations": {
                "python_results": learning_priorities,
                "llm_results": None,
                "fallback_results": learning_priorities["recommendations"]
            },

            "overall_explanation": None,

            "evidence_validation": {
                "status": "not_available",
                "reason": "LLM evidence extraction was unavailable."
            },

            "recommendation_quality": {
                "status": "not_evaluated",
                "overall_pass": None,
                "recommendations": []
            }
        }

    # Python is authoritative for matched skills.
    claims = {
        "skills": (
            skill_gaps.get("matched_required_skills", [])
            + skill_gaps.get("matched_preferred_skills", [])
        ),
        "education": llm_result["education_claims"],
        "experience": llm_result["experience_claims"],
        "projects": llm_result["project_claims"],
        "certifications": llm_result["certification_claims"]
    }

    evidence_validation = validate_candidate_evidence(
        claims,
        resume_data
    )

    recommendation_quality = evaluate_recommendation_quality(
        llm_result["learning_recommendations"]
    )

    return {
        "ranking": ranking_data,
        "llm_status": {
            "status": "success",
            "reason": None
        },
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
        "overall_explanation": llm_result["overall_explanation"],
        "evidence_validation": evidence_validation,
        "recommendation_quality": recommendation_quality
    }




