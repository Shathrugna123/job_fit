def evaluate_skill_gap_output(expected, actual):

    results = {}

    # Check required fields
    required_fields = [
        "matched_required_skills",
        "missing_required_skills",
        "matched_preferred_skills",
        "required_skill_coverage_percentage"
    ]

    results["required_fields_present"] = all(
        field in actual for field in required_fields
    )

    if not results["required_fields_present"]:
        results["overall_pass"] = False
        return results

    # Compare skill lists
    skill_fields = [
        "matched_required_skills",
        "missing_required_skills",
        "matched_preferred_skills"
    ]

    for field in skill_fields:

        expected_skills = {
            skill.lower()
            for skill in expected.get(field, [])
        }

        actual_skills = {
            skill.lower()
            for skill in actual.get(field, [])
            if isinstance(skill, str)
        }

        results[field + "_consistent"] = (
            expected_skills == actual_skills
        )

    # Compare coverage percentage
    expected_coverage = expected.get(
        "required_skill_coverage_percentage"
    )

    actual_coverage = actual.get(
        "required_skill_coverage_percentage"
    )

    results["coverage_consistent"] = (
        expected_coverage == actual_coverage
    )

    results["overall_pass"] = all(results.values())

    return results


def evaluate_recommendation_priorities(expected, actual):

    expected_items = {
        item["skill"].lower(): item["priority"]
        for item in expected.get("recommendations", [])
    }

    actual_items = {
        item["skill"].lower(): item["priority"]
        for item in actual.get("learning_recommendations", [])
        if isinstance(item, dict)
        and isinstance(item.get("skill"), str)
        and isinstance(item.get("priority"), str)
    }

    results = {
        "skills_consistent": (
            set(expected_items) == set(actual_items)
        ),
        "priorities_consistent": (
            expected_items == actual_items
        )
    }

    results["overall_pass"] = all(results.values())

    return results
