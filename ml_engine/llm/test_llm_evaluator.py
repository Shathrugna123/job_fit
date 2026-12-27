from ml_engine.llm.llm_evaluator import (
    evaluate_skill_gap_output,
    evaluate_recommendation_priorities
)

expected_skill_gaps = {
    "matched_required_skills": ["Python", "Django", "PostgreSQL"],
    "missing_required_skills": ["Docker"],
    "matched_preferred_skills": [],
    "missing_preferred_skills": ["AWS", "Git"],
    "required_skill_coverage_percentage": 75.0
}

# Test 1: Incorrect skill gap output
actual_skill_gaps = {
    "matched_required_skills": ["Python", "Django", "PostgreSQL", "Docker"],
    "missing_required_skills": [],
    "matched_preferred_skills": [],
    "missing_preferred_skills": ["AWS", "Git"],
    "required_skill_coverage_percentage": 100.0
}

skill_results = evaluate_skill_gap_output(
    expected_skill_gaps,
    actual_skill_gaps
)

print("\n========== TEST 1: INCORRECT SKILL GAP ==========")
print(skill_results)


expected_recommendations = {
    "recommendations": [
        {"skill": "Docker", "priority": "High"},
        {"skill": "AWS", "priority": "Medium"},
        {"skill": "Git", "priority": "Medium"}
    ]
}

# Test 2: Incorrect recommendation priority
actual_recommendations = {
    "learning_recommendations": [
        {"skill": "Docker", "priority": "High"},
        {"skill": "AWS", "priority": "Low"},
        {"skill": "Git", "priority": "Medium"}
    ]
}

recommendation_results = evaluate_recommendation_priorities(
    expected_recommendations,
    actual_recommendations
)

print("\n========== TEST 2: INCORRECT PRIORITY ==========")
print(recommendation_results)


# Test 3: Duplicate recommended skill
duplicate_recommendations = {
    "learning_recommendations": [
        {"skill": "Docker", "priority": "High"},
        {"skill": "Docker", "priority": "High"},
        {"skill": "AWS", "priority": "Medium"},
        {"skill": "Git", "priority": "Medium"}
    ]
}

duplicate_results = evaluate_recommendation_priorities(
    expected_recommendations,
    duplicate_recommendations
)

print("\n========== TEST 3: DUPLICATE SKILLS ==========")
print(duplicate_results)


# Test 4: Malformed recommendation entry
malformed_recommendations = {
    "learning_recommendations": [
        {"skill": "Docker", "priority": "High"},
        {"skill": "AWS"},
        {"skill": "Git", "priority": "Medium"}
    ]
}

malformed_results = evaluate_recommendation_priorities(
    expected_recommendations,
    malformed_recommendations
)

print("\n========== TEST 4: MALFORMED RECOMMENDATION ==========")
print(malformed_results)


# Test 5: Invalid skill-list data type
invalid_skill_gaps = {
    "matched_required_skills": "Python",
    "missing_required_skills": ["Docker"],
    "matched_preferred_skills": [],
    "missing_preferred_skills": ["AWS", "Git"],
    "required_skill_coverage_percentage": 75.0
}

invalid_results = evaluate_skill_gap_output(
    expected_skill_gaps,
    invalid_skill_gaps
)

print("\n========== TEST 5: INVALID SKILL DATA TYPE ==========")
print(invalid_results)
