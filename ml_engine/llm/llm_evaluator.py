def evaluate_skill_gap_output(expected, actual):

    required_fields = [
        "matched_required_skills",
        "missing_required_skills",
        "matched_preferred_skills",
        "missing_preferred_skills",
        "required_skill_coverage_percentage"
    ]

    results = {}

    results["required_fields_present"] = (
        isinstance(actual, dict)
        and all(field in actual for field in required_fields)
    )

    if not results["required_fields_present"]:
        results["overall_pass"] = False
        return results

    skill_fields = [
        "matched_required_skills",
        "missing_required_skills",
        "matched_preferred_skills",
        "missing_preferred_skills"
    ]

    results["skill_fields_valid"] = all(
        isinstance(expected.get(field), list)
        and isinstance(actual.get(field), list)
        and all(isinstance(skill, str) for skill in expected[field])
        and all(isinstance(skill, str) for skill in actual[field])
        for field in skill_fields
    )

    if not results["skill_fields_valid"]:
        results["overall_pass"] = False
        return results

    for field in skill_fields:

        expected_skills = [
            skill.strip().lower()
            for skill in expected[field]
        ]

        actual_skills = [
            skill.strip().lower()
            for skill in actual[field]
        ]

        results[field + "_consistent"] = (
            len(actual_skills) == len(set(actual_skills))
            and sorted(expected_skills) == sorted(actual_skills)
        )

    expected_coverage = expected.get(
        "required_skill_coverage_percentage"
    )

    actual_coverage = actual.get(
        "required_skill_coverage_percentage"
    )

    results["coverage_type_valid"] = (
        expected_coverage is None
        or isinstance(expected_coverage, (int, float))
    ) and (
        actual_coverage is None
        or isinstance(actual_coverage, (int, float))
    )

    results["coverage_consistent"] = (
        results["coverage_type_valid"]
        and expected_coverage == actual_coverage
    )

    results["overall_pass"] = all(results.values())

    return results


def evaluate_recommendation_priorities(expected, actual):

    results = {}

    expected_list = expected.get("recommendations")
    actual_list = actual.get("learning_recommendations")

    results["recommendation_lists_valid"] = (
        isinstance(expected_list, list)
        and isinstance(actual_list, list)
    )

    if not results["recommendation_lists_valid"]:
        results["overall_pass"] = False
        return results

    def valid_items(items):
        return all(
            isinstance(item, dict)
            and isinstance(item.get("skill"), str)
            and isinstance(item.get("priority"), str)
            for item in items
        )

    results["recommendation_items_valid"] = (
        valid_items(expected_list)
        and valid_items(actual_list)
    )

    if not results["recommendation_items_valid"]:
        results["overall_pass"] = False
        return results

    expected_items = [
        (
            item["skill"].strip().lower(),
            item["priority"].strip().lower()
        )
        for item in expected_list
    ]

    actual_items = [
        (
            item["skill"].strip().lower(),
            item["priority"].strip().lower()
        )
        for item in actual_list
    ]

    expected_skills = [item[0] for item in expected_items]
    actual_skills = [item[0] for item in actual_items]

    results["no_duplicate_skills"] = (
        len(actual_skills) == len(set(actual_skills))
    )

    results["skills_consistent"] = (
        sorted(expected_skills) == sorted(actual_skills)
    )

    results["priorities_consistent"] = (
        sorted(expected_items) == sorted(actual_items)
    )

    results["overall_pass"] = all(results.values())

    return results


def evaluate_recommendation_quality(recommendations):

    required_fields = [
        "skill",
        "purpose",
        "job_relevance",
        "topics_to_learn",
        "practical_exercise",
        "mini_project"
    ]

    results = {
        "recommendation_list_valid": isinstance(recommendations, list),
        "recommendations": [],
        "overall_pass": False
    }

    if not results["recommendation_list_valid"]:
        return results

    if not recommendations:
        results["overall_pass"] = True
        return results

    for index, recommendation in enumerate(recommendations):

        item_result = {
            "index": index,
            "is_object": isinstance(recommendation, dict)
        }

        if not item_result["is_object"]:
            item_result["overall_pass"] = False
            results["recommendations"].append(item_result)
            continue

        for field in required_fields:
            item_result[field + "_valid"] = (
                field in recommendation
            )

        for field in [
            "skill",
            "purpose",
            "job_relevance",
            "practical_exercise",
            "mini_project"
        ]:
            value = recommendation.get(field)

            item_result[field + "_valid"] = (
                isinstance(value, str)
                and bool(value.strip())
            )

        topics = recommendation.get("topics_to_learn")

        item_result["topics_to_learn_valid"] = (
            isinstance(topics, list)
            and len(topics) > 0
            and all(
                isinstance(topic, str) and topic.strip()
                for topic in topics
            )
        )

        item_result["overall_pass"] = all(
            value
            for key, value in item_result.items()
            if key.endswith("_valid")
        )

        results["recommendations"].append(item_result)

    results["overall_pass"] = all(
        item["overall_pass"]
        for item in results["recommendations"]
    )

    return results

