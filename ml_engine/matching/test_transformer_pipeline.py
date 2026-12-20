from ml_engine.matching.transformer_pipeline import (
    calculate_transformer_match
)

resume_data = {
    "skills": ["Python", "Django", "PostgreSQL", "REST API"],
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
    "required_skills": ["Python", "Django", "SQL"],
    "preferred_skills": ["Docker"],
    "responsibilities": [
        "Develop backend APIs.",
        "Build and maintain database systems."
    ]
}

results = calculate_transformer_match(
    resume_data,
    jd_data
)

print("\nTransformer Matching Results")

print("Section Scores:")

for section, score in results["section_scores"].items():
    print(f"{section}: {score}")

print("\nFinal Transformer Score:", results["transformer_score"])