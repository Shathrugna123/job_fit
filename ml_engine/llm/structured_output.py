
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
    Check whether all required fields exist.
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

    list_fields = required_fields[1:]

    for field in list_fields:

        if not isinstance(data[field], list):
            raise ValueError(
                f"{field} must be a list."
            )

    return True
