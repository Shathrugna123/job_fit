from ml_engine.llm.skill_gap_analyzer import analyze_skill_gaps


resume_data = {
    "skills": [
        "Python",
        "Django",
        "PostgreSQL"
    ]
}

jd_data = {
    "required_skills": [
        "Python",
        "Django",
        "Docker",
        "PostgreSQL"
    ],
    "preferred_skills": [
        "AWS",
        "Git"
    ]
}


result = analyze_skill_gaps(resume_data, jd_data)


print("\n========== SKILL GAP ANALYSIS ==========\n")

for key, value in result.items():
    print(f"{key}: {value}")
