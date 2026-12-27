import json


def parse_llm_json(response):

    """
    Convert the LLM response into a Python dictionary.
    """

    try:
        result = json.loads(response)

    except json.JSONDecodeError as error:
        raise ValueError(
            f"LLM returned invalid JSON: {error}"
        )

    if not isinstance(result, dict):
        raise ValueError("LLM output must be a JSON object.")

    return result


def validate_llm_output(data):

    """
    Validate the original seven-field LLM output.
    """

    required_fields = [
        "overall_explanation",
        "matched_required_skills",
        "missing_required_skills",
        "matched_preferred_skills",
        "strengths",
        "weaknesses",
        "recommendations"
    ]

    for field in required_fields:
        if field not in data:
            raise ValueError(
                f"Missing required field: {field}"
            )

    if not isinstance(data["overall_explanation"], str):
        raise ValueError(
            "overall_explanation must be a string."
        )

    for field in required_fields[1:]:
        if not isinstance(data[field], list):
            raise ValueError(
                f"{field} must be a list."
            )

    return True


def validate_combined_llm_output(data, expected_recommendations):

    """
    Validate the combined LLM response, evidence fields,
    and recommendation consistency.
    """

    required_fields = [
        "overall_explanation",
        "skill_gap_explanation",
        "strength_explanation",
        "learning_recommendations",
        "education_claims",
        "experience_claims",
        "project_claims",
        "certification_claims"
    ]

    if not isinstance(data, dict):
        raise ValueError("LLM output must be a dictionary.")

    for field in required_fields:
        if field not in data:
            raise ValueError(
                f"Missing required field: {field}"
            )

    string_fields = [
        "overall_explanation",
        "skill_gap_explanation",
        "strength_explanation"
    ]

    for field in string_fields:
        if not isinstance(data[field], str):
            raise ValueError(
                f"{field} must be a string."
            )

    evidence_fields = [
        "education_claims",
        "experience_claims",
        "project_claims",
        "certification_claims"
    ]

    for field in evidence_fields:

        if not isinstance(data[field], list):
            raise ValueError(
                f"{field} must be a list."
            )

        if not all(
            isinstance(item, str) and item.strip()
            for item in data[field]
        ):
            raise ValueError(
                f"Every item in {field} must be a non-empty string."
            )

    recommendations = data["learning_recommendations"]

    if not isinstance(recommendations, list):
        raise ValueError(
            "learning_recommendations must be a list."
        )

    required_recommendation_fields = [
        "skill",
        "priority",
        "purpose",
        "job_relevance",
        "topics_to_learn",
        "practical_exercise",
        "mini_project"
    ]

    for item in recommendations:

        if not isinstance(item, dict):
            raise ValueError(
                "Every recommendation must be an object."
            )

        for field in required_recommendation_fields:
            if field not in item:
                raise ValueError(
                    f"Missing recommendation field: {field}"
                )

        for field in [
            "skill",
            "priority",
            "purpose",
            "job_relevance",
            "practical_exercise",
            "mini_project"
        ]:
            if not isinstance(item[field], str):
                raise ValueError(
                    f"Recommendation field {field} must be a string."
                )

        if not isinstance(item["topics_to_learn"], list):
            raise ValueError(
                "topics_to_learn must be a list."
            )

        if not all(
            isinstance(topic, str)
            for topic in item["topics_to_learn"]
        ):
            raise ValueError(
                "Every learning topic must be a string."
            )

    expected_items = expected_recommendations.get(
        "recommendations", []
    )

    expected_map = {
        item["skill"].strip().lower(): item["priority"].strip().lower()
        for item in expected_items
    }

    actual_map = {
        item["skill"].strip().lower(): item["priority"].strip().lower()
        for item in recommendations
    }

    if len(actual_map) != len(recommendations):
        raise ValueError(
            "Duplicate skills found in LLM recommendations."
        )

    if expected_map != actual_map:
        raise ValueError(
            "LLM recommendation skills or priorities "
            "do not match Python-generated results."
        )

    return True
