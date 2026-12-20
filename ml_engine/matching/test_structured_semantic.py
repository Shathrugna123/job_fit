
import json

from ml_engine.matching.structured_semantic_pipeline import (
    run_structured_matching
)

resume_path = (
    "dataset/resumes/resume_2_sap_abap_developer.pdf"
)

jd_path = r"C:\Users\shath\Downloads\jd1.pdf"

result = run_structured_matching(
    resume_path,
    jd_path
)

print("\n========== STRUCTURED SEMANTIC MATCHING ==========\n")

print(json.dumps(result, indent=4, ensure_ascii=False))
