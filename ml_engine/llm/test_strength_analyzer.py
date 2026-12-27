from ml_engine.llm.strength_analyzer import (
    analyze_strengths_weaknesses
)

resume_data = {
    "skills": ["Python", "Django", "PostgreSQL"],
    "experience": [],
    "projects": ["JobFit AI"],
    "education": ["B.Tech Computer Science"],
    "certifications": []
}

jd_data = {
    "required_skills": [
        "Python",
        "Django",
        "Docker",
        "PostgreSQL"
    ],
    "preferred_skills": ["AWS", "Git"]
}

result = analyze_strengths_weaknesses(
    resume_data,
    jd_data
)

print("\n========== STRENGTHS & WEAKNESSES ==========\n")

print(result)
