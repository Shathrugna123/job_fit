def generate_skill_recommendations(skill_gap_results):

    missing_required = skill_gap_results.get(
        "missing_required_skills", []
    )

    missing_preferred = skill_gap_results.get(
        "missing_preferred_skills", []
    )

    recommendations = []

    for skill in missing_required:
        recommendations.append({
            "skill": skill,
            "priority": "High",
            "reason": "Required skill not found in resume."
        })

    for skill in missing_preferred:
        recommendations.append({
            "skill": skill,
            "priority": "Medium",
            "reason": "Preferred skill not found in resume."
        })

    return {
        "recommendations": recommendations,
        "total_missing_required": len(missing_required),
        "total_missing_preferred": len(missing_preferred)
    }
