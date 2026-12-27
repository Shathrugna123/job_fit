import json
from copy import deepcopy
from unittest.mock import patch

from ml_engine.llm.llm_pipeline import analyze_candidate


resume_data = {
    "skills": ["Python", "Django", "PostgreSQL"],
    "education": [{"degree": "B.Tech"}],
    "experience": [],
    "projects": [{"name": "JobFit AI"}],
    "certifications": []
}

jd_data = {
    "job_info": {
        "title": "Python Backend Developer"
    },
    "required_skills": [
        "Python", "Django", "Docker", "PostgreSQL"
    ],
    "preferred_skills": ["AWS", "Git"]
}

ranking_data = {
    "hybrid_score": 0.85,
    "tfidf_score": 0.80,
    "bm25_score": 0.75,
    "semantic_score": 0.90,
    "transformer_score": 0.85,
    "bert_score": 0.88
}


valid_response = {
    "overall_explanation": "The resume contains evidence of Python and Django skills.",
    "skill_gap_explanation": "Docker is not found in the supplied resume skills.",
    "strength_explanation": "The resume lists Python, Django and a JobFit AI project.",
    "learning_recommendations": [
        {
            "skill": "Docker",
            "priority": "High",
            "purpose": "Containerize applications.",
            "job_relevance": "Docker is a required job skill.",
            "topics_to_learn": ["Images", "Containers"],
            "practical_exercise": "Containerize a Django application.",
            "mini_project": "Build a Dockerized Django application."
        },
        {
            "skill": "AWS",
            "priority": "Medium",
            "purpose": "Work with cloud infrastructure.",
            "job_relevance": "AWS is a preferred job skill.",
            "topics_to_learn": ["EC2", "S3"],
            "practical_exercise": "Explore AWS services.",
            "mini_project": "Host a small application."
        },
        {
            "skill": "Git",
            "priority": "Medium",
            "purpose": "Track code changes.",
            "job_relevance": "Git is a preferred job skill.",
            "topics_to_learn": ["Commits", "Branches"],
            "practical_exercise": "Create a Git repository.",
            "mini_project": "Version-control a Django project."
        }
    ]
}


def run_pipeline_with_response(response):

    with patch(
        "ml_engine.llm.llm_pipeline.OpenRouterClient"
    ) as mock_client_class:

        mock_client = mock_client_class.return_value
        mock_client.generate_response.return_value = response

        result = analyze_candidate(
            resume_data,
            jd_data,
            ranking_data
        )

        assert mock_client.generate_response.call_count == 1

        return result


# TEST 1: Valid response
print("\n========== TEST 1: VALID RESPONSE ==========")

result = run_pipeline_with_response(
    json.dumps(valid_response)
)

assert result["ranking"] == ranking_data
assert result["skill_gap_analysis"]["python_results"][
    "required_skill_coverage_percentage"
] == 75.0

assert len(result["learning_recommendations"]["llm_results"]) == 3

print("PASSED: Valid response accepted.")


# Helper for failure tests
def expect_failure(test_name, response):

    print(f"\n========== {test_name} ==========")

    try:
        run_pipeline_with_response(response)

    except ValueError as error:
        print("PASSED: Invalid response rejected.")
        print("Reason:", error)
        return

    raise AssertionError(
        f"{test_name} failed: invalid response was accepted."
    )


# TEST 2: Invalid JSON
expect_failure(
    "TEST 2: INVALID JSON",
    "{invalid json"
)


# TEST 3: Missing required field
missing_field = deepcopy(valid_response)
del missing_field["skill_gap_explanation"]

expect_failure(
    "TEST 3: MISSING FIELD",
    json.dumps(missing_field)
)


# TEST 4: Incorrect priority
incorrect_priority = deepcopy(valid_response)
incorrect_priority["learning_recommendations"][0]["priority"] = "Low"

expect_failure(
    "TEST 4: INCORRECT PRIORITY",
    json.dumps(incorrect_priority)
)


# TEST 5: Duplicate skill
duplicate_skill = deepcopy(valid_response)
duplicate_skill["learning_recommendations"].append(
    deepcopy(duplicate_skill["learning_recommendations"][0])
)

expect_failure(
    "TEST 5: DUPLICATE SKILL",
    json.dumps(duplicate_skill)
)


print("\n========== FINAL RESULT ==========")
print("ALL FIVE PIPELINE TESTS PASSED")
