from ml_engine.llm.recommendation_engine import (
    generate_skill_recommendations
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


result = generate_skill_recommendations(
    skill_gap_results
)


print("\n========== SKILL RECOMMENDATIONS ==========\n")

for recommendation in result["recommendations"]:
    print(recommendation)

print("\nSummary:")
print("Missing required:", result["total_missing_required"])
print("Missing preferred:", result["total_missing_preferred"])
