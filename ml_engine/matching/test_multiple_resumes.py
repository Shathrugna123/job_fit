
from pathlib import Path

from ml_engine.resume_parser.pdf_extractor import extract_pdf
from ml_engine.jd_extractor.jd_text_extractor import extract_jd_text
from ml_engine.matching.retrieval_pipeline import retrieve_documents


resume_folder = Path("dataset/resumes")

resume_files = [
    resume_folder / "sample_resume.pdf",
    resume_folder / "resume_2_sap_abap_developer.pdf",
    resume_folder / "resume_3_java_erp_developer.pdf",
    resume_folder / "resume_4_python_ml_engineer.pdf"
]

jd_path = Path(r"C:\Users\shath\Downloads\jd1.pdf")

# Extract all resumes
candidate_documents = []
candidate_names = []

for resume_path in resume_files:
    resume_text = extract_pdf(resume_path)
    candidate_documents.append(resume_text)
    candidate_names.append(resume_path.stem)

# Extract job description
jd_text = extract_jd_text(jd_path)

# Retrieve and rank candidates
results = retrieve_documents(
    candidate_documents,
    jd_text,
    top_n=4
)

print("\n========== RECRUITER CANDIDATE RANKING ==========\n")

for rank, result in enumerate(results, start=1):
    candidate_id = result["document_id"]

    print(f"Rank: {rank}")
    print(f"Candidate: {candidate_names[candidate_id]}")
    print(f"BM25 Score: {result['bm25_score']}")
    print("-" * 50)
