from ml_engine.llm.structured_output import (
    parse_llm_json,
    validate_llm_output
)


sample_response = """
{
    "overall_explanation": "The candidate matches three required skills.",
    "matched_required_skills": ["Python", "Django", "PostgreSQL"],
    "missing_required_skills": ["Docker"],
    "matched_preferred_skills": [],
    "strengths": ["Backend development skills"],
    "weaknesses": ["Docker not listed"],
    "recommendations": ["Learn Docker"]
}
"""


result = parse_llm_json(sample_response)

is_valid = validate_llm_output(result)

print("Parsed JSON:")
print(result)

print("\nValidation result:", is_valid)