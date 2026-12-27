from ml_engine.llm.structured_output import (
    validate_combined_llm_output
)


expected_recommendations = {
    "recommendations": [
        {"skill": "Docker", "priority": "High"},
        {"skill": "AWS", "priority": "Medium"},
        {"skill": "Git", "priority": "Medium"}
    ]
}


valid_output = {
    "overall_explanation": "The candidate matches several required skills.",
    "skill_gap_explanation": "Docker is not found in the resume.",
    "strength_explanation": "Python and Django are supported by resume evidence.",

    "education_claims": ["B.Tech"],
    "experience_claims": [],
    "project_claims": ["JobFit AI"],
    "certification_claims": [],

    "learning_recommendations": [
        {
            "skill": "Docker",
            "priority": "High",
            "purpose": "Containerize applications.",
            "job_relevance": "Docker is a required skill.",
            "topics_to_learn": ["Images", "Containers", "Docker Compose"],
            "practical_exercise": "Containerize a Django application.",
            "mini_project": "Deploy a Django application using Docker."
        },
        {
            "skill": "AWS",
            "priority": "Medium",
            "purpose": "Use cloud infrastructure.",
            "job_relevance": "AWS is a preferred skill.",
            "topics_to_learn": ["EC2", "S3"],
            "practical_exercise": "Launch a test application.",
            "mini_project": "Host a small application on AWS."
        },
        {
            "skill": "Git",
            "priority": "Medium",
            "purpose": "Track code changes.",
            "job_relevance": "Git is a preferred skill.",
            "topics_to_learn": ["Commits", "Branches"],
            "practical_exercise": "Create a Git repository.",
            "mini_project": "Version-control a Django project."
        }
    ]
}


# TEST 1: Valid response
print("\n========== TEST 1: VALID OUTPUT ==========")

assert validate_combined_llm_output(
    valid_output,
    expected_recommendations
) is True

print("PASSED")


# TEST 2: Incorrect priority
print("\n========== TEST 2: INCORRECT PRIORITY ==========")

invalid_priority = {
    **valid_output,
    "learning_recommendations": [
        {**item}
        for item in valid_output["learning_recommendations"]
    ]
}

invalid_priority["learning_recommendations"][0]["priority"] = "Low"

try:
    validate_combined_llm_output(
        invalid_priority,
        expected_recommendations
    )
    raise AssertionError("Incorrect priority was not detected.")

except ValueError as error:
    print("PASSED:", error)


# TEST 3: Missing recommendation field
print("\n========== TEST 3: MISSING FIELD ==========")

missing_field = {
    **valid_output,
    "learning_recommendations": [
        {**item}
        for item in valid_output["learning_recommendations"]
    ]
}

del missing_field["learning_recommendations"][0]["mini_project"]

try:
    validate_combined_llm_output(
        missing_field,
        expected_recommendations
    )
    raise AssertionError("Missing field was not detected.")

except ValueError as error:
    print("PASSED:", error)


# TEST 4: Missing evidence field
print("\n========== TEST 4: MISSING EVIDENCE FIELD ==========")

missing_evidence = dict(valid_output)
del missing_evidence["education_claims"]

try:
    validate_combined_llm_output(
        missing_evidence,
        expected_recommendations
    )
    raise AssertionError("Missing evidence field was not detected.")

except ValueError as error:
    print("PASSED:", error)


print("\nALL COMBINED OUTPUT TESTS PASSED")
