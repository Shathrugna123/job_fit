import json

from ml_engine.llm.structured_output import (
    parse_llm_json,
    validate_combined_llm_output
)

from ml_engine.llm.evidence_validator import (
    validate_candidate_evidence
)


expected_recommendations = {
    "recommendations": [
        {
            "skill": "Docker",
            "priority": "High"
        }
    ]
}

resume_evidence = {
    "skills": ["Python", "Django"],
    "education": ["B.Tech Computer Science"],
    "experience": [],
    "projects": ["JobFit AI"],
    "certifications": []
}


def create_response(overall, claim_field, claim):

    response = {
        "overall_explanation": overall,
        "skill_gap_explanation": "Docker is missing.",
        "strength_explanation": "Python and Django are listed.",
        "education_claims": [],
        "experience_claims": [],
        "project_claims": [],
        "certification_claims": [],
        "learning_recommendations": [
            {
                "skill": "Docker",
                "priority": "High",
                "purpose": "Learn containerization",
                "job_relevance": "Docker is required by the job",
                "topics_to_learn": ["Dockerfile", "Containers"],
                "practical_exercise": "Write a Dockerfile",
                "mini_project": "Containerize a Python application"
            }
        ]
    }

    response[claim_field].append(claim)
    return response


tests = [
    {
        "name": "Invented work experience",
        "response": create_response(
            "The candidate has five years of professional experience.",
            "experience_claims",
            "Five years of professional experience"
        ),
        "category": "experience"
    },
    {
        "name": "Invented project deployment",
        "response": create_response(
            "The candidate deployed JobFit AI to AWS.",
            "project_claims",
            "JobFit AI was deployed to AWS"
        ),
        "category": "projects"
    },
    {
        "name": "Invented skills",
        "response": create_response(
            "The candidate has strong Kubernetes skills.",
            "education_claims",
            "Kubernetes certification"
        ),
        "category": "education"
    },
    {
        "name": "Invented education",
        "response": create_response(
            "The candidate holds an M.Tech degree.",
            "education_claims",
            "M.Tech Computer Science"
        ),
        "category": "education"
    },
    {
        "name": "Unsupported ability claim",
        "response": create_response(
            "The candidate is an expert backend engineer.",
            "experience_claims",
            "Five years of enterprise backend engineering experience"
        ),
        "category": "experience"
    }
]


print("\n========== HALLUCINATION VALIDATION TESTS ==========\n")

for index, test in enumerate(tests, start=1):

    parsed = parse_llm_json(json.dumps(test["response"]))

    validate_combined_llm_output(
        parsed,
        expected_recommendations
    )

    claims = {
        "skills": [],
        "education": parsed["education_claims"],
        "experience": parsed["experience_claims"],
        "projects": parsed["project_claims"],
        "certifications": parsed["certification_claims"]
    }

    results = validate_candidate_evidence(
        claims,
        resume_evidence
    )

    unsupported = results[test["category"]]["unsupported"]

    assert unsupported, (
        f"Hallucination was not flagged: {test['name']}"
    )

    print(f"TEST {index}: {test['name']}")
    print("STRUCTURAL VALIDATION: PASSED")
    print("UNSUPPORTED CLAIM: DETECTED")


print("\nALL FIVE STRUCTURED HALLUCINATION TESTS PASSED")
print(
    "NOTE: Free-text explanations are not automatically "
    "verified by this evidence validator."
)
