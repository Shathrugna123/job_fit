import json

from ml_engine.llm.strength_pipeline import (
    generate_strength_analysis
)


resume_data = {
    "skills": ["Python", "Django", "PostgreSQL"],
    "experience": [],
    "projects": ["JobFit AI"],
    "education": ["B.Tech Computer Science"],
    "certifications": []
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


result = generate_strength_analysis(
    resume_data,
    jd_data
)

print("\n========== JOBFIT AI STRENGTH ANALYSIS ==========\n")

print(json.dumps(
    result,
    indent=4,
    ensure_ascii=False
))
