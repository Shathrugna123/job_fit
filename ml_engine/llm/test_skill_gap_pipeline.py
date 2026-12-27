import json

from ml_engine.llm.skill_gap_pipeline import (
    generate_skill_gap_analysis
)


resume_data = {
    "skills": [
        "Python",
        "Django",
        "PostgreSQL"
    ]
}

jd_data = {
    "job_info": {
        "title": "Python Backend Developer"
    },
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


result = generate_skill_gap_analysis(
    resume_data,
    jd_data
)

print("\n========== JOBFIT AI SKILL GAP ANALYSIS ==========\n")

print(json.dumps(
    result,
    indent=4,
    ensure_ascii=False
))
