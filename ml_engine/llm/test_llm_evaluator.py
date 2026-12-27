from ml_engine.llm.llm_evaluator import (
    evaluate_skill_gap_output,
    evaluate_recommendation_priorities
)


expected_skill_gaps = {
    "matched_required_skills": [
        "Python",
        "Django",
        "PostgreSQL"
    ],
    "missing_required_skills": [
        "Docker"
    ],
    "matched_preferred_skills": [],
    "required_skill_coverage_percentage": 75.0
}


actual_skill_gaps = {
    "matched_required_skills": [
        "Python",
        "Django",
        "PostgreSQL"
    ],
    "missing_required_skills": [
        "Docker"
    ],
    "matched_preferred_skills": [],
    "required_skill_coverage_percentage": 75.0
}


expected_recommendations = {
    "recommendations": [
        {"skill": "Docker", "priority": "High"},
        {"skill": "AWS", "priority": "Medium"},
        {"skill": "Git", "priority": "Medium"}
    ]
}


actual_recommendations = {
    "learning_recommendations": [
        {"skill": "Docker", "priority": "High"},
        {"skill": "AWS", "priority": "Medium"},
        {"skill": "Git", "priority": "Medium"}
    ]
}


skill_results = evaluate_skill_gap_output(
    expected_skill_gaps,
    actual_skill_gaps
)

recommendation_results = evaluate_recommendation_priorities(
    expected_recommendations,
    actual_recommendations
)


print("\n========== SKILL GAP EVALUATION ==========\n")
print(skill_results)

print("\n========== RECOMMENDATION EVALUATION ==========\n")
print(recommendation_results)
