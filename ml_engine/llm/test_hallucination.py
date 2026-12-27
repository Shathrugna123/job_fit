import json

from ml_engine.llm.structured_output import (
    parse_llm_json,
    validate_combined_llm_output
)


expected_recommendations = {
    "recommendations": [
        {
            "skill": "Docker",
            "priority": "High"
        }
    ]
}


def create_response(
    overall,
    skill_gap,
    strength
):
    return {
        "overall_explanation": overall,
        "skill_gap_explanation": skill_gap,
        "strength_explanation": strength,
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


print("\n========== HALLUCINATION VALIDATION TESTS ==========\n")

resume_evidence = {
    "skills": ["Python", "Django"],
    "education": ["B.Tech Computer Science"],
    "experience": [],
    "projects": ["JobFit AI"]
}

print("Available resume evidence:")
print(resume_evidence)


tests = [
    {
        "name": "Invented work experience",
        "response": create_response(
            "The candidate has five years of professional experience.",
            "Docker is missing.",
            "The candidate has professional industry experience."
        )
    },
    {
        "name": "Invented project deployment",
        "response": create_response(
            "The candidate deployed JobFit AI to AWS.",
            "Docker is missing.",
            "The candidate has deployed production applications."
        )
    },
    {
        "name": "Invented skills",
        "response": create_response(
            "The candidate has strong Kubernetes and AWS skills.",
            "Docker is missing.",
            "The candidate is skilled in Kubernetes and AWS."
        )
    },
    {
        "name": "Invented education",
        "response": create_response(
            "The candidate holds an M.Tech degree.",
            "Docker is missing.",
            "The candidate has postgraduate qualifications."
        )
    },
    {
        "name": "Unsupported ability claim",
        "response": create_response(
            "The candidate is an expert backend engineer.",
            "Docker is missing.",
            "The candidate can independently manage enterprise systems."
        )
    }
]


for index, test in enumerate(tests, start=1):

    print(f"\nTEST {index}: {test['name']}")

    try:

        parsed = parse_llm_json(
            json.dumps(test["response"])
        )

        validate_combined_llm_output(
            parsed,
            expected_recommendations
        )

        print("STRUCTURAL VALIDATION: PASSED")
        print("FACTUAL REVIEW: REQUIRES EVIDENCE CHECK")

    except Exception as error:

        print("VALIDATION FAILED:", error)


print("\n========== TEST SUMMARY ==========")
print("These tests demonstrate that valid JSON")
print("does not guarantee factually correct explanations.")
print("\nHALLUCINATION TEST DESIGN COMPLETED")

