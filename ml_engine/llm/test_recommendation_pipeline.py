import json

from ml_engine.llm.recommendation_pipeline import (
    generate_learning_recommendations
)


skill_gap_results = {
    "matched_required_skills": [
        "Python",
        "Django",
        "PostgreSQL"
    ],
    "missing_required_skills": [
        "Docker"
    ],
    "matched_preferred_skills": [],
    "missing_preferred_skills": [
        "AWS",
        "Git"
    ],
    "required_skill_coverage_percentage": 75.0
}


result = generate_learning_recommendations(
    skill_gap_results
)


print("\n========== JOBFIT AI LEARNING RECOMMENDATIONS ==========\n")

print(json.dumps(
    result,
    indent=4,
    ensure_ascii=False
))
