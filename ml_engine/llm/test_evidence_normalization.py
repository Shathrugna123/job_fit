from ml_engine.llm.evidence_validator import (
    normalize_text,
    validate_candidate_evidence
)


resume_data = {
    "skills": ["Python", "Django"],
    "education": ["B.Tech Computer Science"],
    "experience": [],
    "projects": ["JobFit AI"],
    "certifications": []
}


claims = {
    "skills": [
        "PYTHON",
        "  django  ",
        "AWS"
    ],
    "education": [
        "B.Tech Computer Science",
        "M.Tech Computer Science"
    ],
    "projects": [
        "JobFit AI",
        "JobFit AI was deployed on AWS"
    ]
}


print("\n========== NORMALIZATION TESTS ==========\n")

print("TEST 1: Uppercase normalization")
assert normalize_text("PYTHON") == "python"
print("PASSED")

print("\nTEST 2: Extra whitespace")
assert normalize_text("  Django   ") == "django"
print("PASSED")

print("\nTEST 3: Surrounding punctuation")
assert normalize_text("...Python!!!") == "python"
print("PASSED")

print("\nTEST 4: Evidence validation")

results = validate_candidate_evidence(
    claims,
    resume_data
)

assert results["skills"]["supported"] == [
    "PYTHON",
    "  django  "
]

assert results["skills"]["unsupported"] == ["AWS"]

assert results["projects"]["supported"] == [
    "JobFit AI"
]

assert results["projects"]["unsupported"] == [
    "JobFit AI was deployed on AWS"
]

print("PASSED")

print("\nALL NORMALIZATION TESTS PASSED")

