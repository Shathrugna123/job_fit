
import json

from ml_engine.matching.retrieval_output import create_retrieval_output

results = [
    {"document_id": 1, "bm25_score": 13.8334},
    {"document_id": 0, "bm25_score": 8.1287},
    {"document_id": 2, "bm25_score": 7.8166}
]

document_names = [
    "sample_resume",
    "resume_2_sap_abap_developer",
    "resume_4_python_ml_engineer"
]

output = create_retrieval_output(results, document_names)

print(json.dumps(output, indent=4))
