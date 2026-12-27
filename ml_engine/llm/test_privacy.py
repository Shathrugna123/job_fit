import json

from ml_engine.llm.llm_pipeline import analyze_candidate
from ml_engine.llm.skill_gap_analyzer import analyze_skill_gaps
from ml_engine.llm.recommendation_engine import generate_skill_recommendations


candidate_name = "PRIVATE_CANDIDATE_123"
resume_filename = "PRIVATE_RESUME_123.pdf"

resume_data = {
    "candidate": candidate_name,
    "email": "private@example.com",
    "skills": ["Python", "Django", "PostgreSQL"],
    "education": [{"degree": "B.Tech Computer Science"}],
    "experience": [],
    "projects": [{"name": "JobFit AI"}],
    "certifications": []
}

jd_data = {
    "job_info": {"title": "Python Backend Developer"},
    "required_skills": [
        "Python",
        "Django",
        "Docker",
        "PostgreSQL"
    ],
    "preferred_skills": ["AWS", "Git"]
}

ranking_data = {
    "candidate": candidate_name,
    "resume_file": resume_filename,
    "hybrid_score": 0.85,
    "tfidf_score": 0.80,
    "bm25_score": 0.75,
    "semantic_score": 0.90,
    "transformer_score": 0.85,
    "bert_score": 0.88
}


expected_gaps = analyze_skill_gaps(resume_data, jd_data)
expected_recommendations = generate_skill_recommendations(
    expected_gaps
)


class FakeOpenRouterClient:

    captured_prompt = ""

    def generate_response(self, prompt):

        FakeOpenRouterClient.captured_prompt = prompt

        recommendations = []

        for item in expected_recommendations["recommendations"]:

            recommendations.append({
                "skill": item["skill"],
                "priority": item["priority"],
                "purpose": "Test purpose",
                "job_relevance": "Test relevance",
                "topics_to_learn": ["Fundamentals"],
                "practical_exercise": "Complete a practice exercise",
                "mini_project": "Build a small project"
            })

        response = {
            "overall_explanation": "Privacy test response.",
            "skill_gap_explanation": "Privacy test response.",
            "strength_explanation": "Privacy test response.",
            "learning_recommendations": recommendations
        }

        return json.dumps(response)


print("\n========== PRIVACY TEST ==========\n")

try:

    import ml_engine.llm.llm_pipeline as pipeline

    original_client = pipeline.OpenRouterClient
    pipeline.OpenRouterClient = FakeOpenRouterClient

    try:
        result = analyze_candidate(
            resume_data,
            jd_data,
            ranking_data
        )
    finally:
        pipeline.OpenRouterClient = original_client

    prompt = FakeOpenRouterClient.captured_prompt

    assert candidate_name not in prompt, (
        "Candidate name leaked into the LLM prompt."
    )

    assert resume_filename not in prompt, (
        "Resume filename leaked into the LLM prompt."
    )

    assert "private@example.com" not in prompt, (
        "Candidate email leaked into the LLM prompt."
    )

    assert "hybrid_score" in prompt, (
        "Ranking score was not included in the prompt."
    )

    assert "0.85" in prompt, (
        "Expected ranking score value was not included."
    )

    assert result["ranking"]["candidate"] == candidate_name, (
        "Original ranking result was not preserved."
    )

    print("PASSED: Candidate name excluded.")
    print("PASSED: Resume filename excluded.")
    print("PASSED: Candidate email excluded.")
    print("PASSED: Ranking scores retained in LLM prompt.")
    print("PASSED: Original ranking preserved.")

    print("\nALL PRIVACY TESTS PASSED")

except Exception as error:

    print("\nPRIVACY TEST FAILED")
    print(type(error).__name__, ":", error)

