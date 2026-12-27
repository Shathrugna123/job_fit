from ml_engine.llm.evidence_validator import (
    collect_resume_evidence,
    validate_candidate_evidence
)


resume_data = {
    "skills": ["Python", "Django", "PostgreSQL"],
    "education": [
        {"degree": "B.Tech Computer Science"}
    ],
    "experience": [],
    "projects": [
        {"name": "JobFit AI"}
    ],
    "certifications": []
}


claims = {
    "skills": [
        "Python",
        "Django",
        "AWS",
        "Kubernetes"
    ],
    "education": [
        "B.Tech Computer Science",
        "M.Tech Computer Science"
    ],
    "experience": [
        "Five years of professional experience"
    ],
    "projects": [
        "JobFit AI",
        "Production AWS deployment"
    ],
    "certifications": [
        "AWS Certified Solutions Architect"
    ]
}


print("\n========== EVIDENCE VALIDATOR TEST ==========\n")

evidence = collect_resume_evidence(resume_data)

print("RESUME EVIDENCE COLLECTED:")
for category, values in evidence.items():
    print(category, ":", values)


results = validate_candidate_evidence(
    claims,
    resume_data
)


print("\nVALIDATION RESULTS:")

for category, result in results.items():

    print("\nCATEGORY:", category)
    print("SUPPORTED:", result["supported"])
    print("UNSUPPORTED:", result["unsupported"])


print("\n========== TEST SUMMARY ==========")

all_passed = (
    results["skills"]["supported"] == ["Python", "Django"]
    and results["skills"]["unsupported"] == ["AWS", "Kubernetes"]
    and results["education"]["supported"] == [
        "B.Tech Computer Science"
    ]
    and results["education"]["unsupported"] == [
        "M.Tech Computer Science"
    ]
    and results["experience"]["unsupported"] == [
        "Five years of professional experience"
    ]
    and results["projects"]["supported"] == ["JobFit AI"]
    and results["projects"]["unsupported"] == [
        "Production AWS deployment"
    ]
    and results["certifications"]["unsupported"] == [
        "AWS Certified Solutions Architect"
    ]
)

if all_passed:
    print("ALL EVIDENCE VALIDATOR TESTS PASSED")
else:
    print("EVIDENCE VALIDATOR TEST FAILED")

