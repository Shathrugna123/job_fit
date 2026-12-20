from ml_engine.matching.section_matcher import match_resume_sections

resume_data = {
    "skills": [
        "Python",
        "Django",
        "PostgreSQL",
        "REST API"
    ],
    "experience": [
        {
            "role": "Backend Developer",
            "description": "Developed REST APIs using Django."
        }
    ],
    "projects": [
        {
            "name": "Job Portal",
            "description": "Built a job portal using Django and PostgreSQL."
        }
    ]
}

jd_data = {
    "required_skills": [
        "Python",
        "Django",
        "SQL"
    ],
    "preferred_skills": [
        "Docker"
    ],
    "responsibilities": [
        "Develop backend APIs.",
        "Build and maintain database systems."
    ]
}

results = match_resume_sections(resume_data, jd_data)

print("\nSection Similarity Results")

for section, score in results.items():
    print(f"{section}: {score}")