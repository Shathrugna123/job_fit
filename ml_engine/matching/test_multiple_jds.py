
from pathlib import Path

from ml_engine.resume_parser.pdf_extractor import extract_pdf
from ml_engine.jd_extractor.jd_text_extractor import extract_jd_text
from ml_engine.matching.retrieval_pipeline import retrieve_documents


# 1. Load one resume
resume_path = Path("dataset/resumes/sample_resume.pdf")
resume_text = extract_pdf(resume_path)

# 2. Load multiple job descriptions
jd_files = [
    Path(r"C:\Users\shath\Downloads\jd1.pdf"),
    Path(r"C:\Users\shath\Downloads\jd2.pdf")
]

job_documents = []
job_names = []

for jd_path in jd_files:
    jd_text = extract_jd_text(jd_path)
    job_documents.append(jd_text)
    job_names.append(jd_path.stem)

# 3. Search and rank jobs
results = retrieve_documents(
    job_documents,
    resume_text,
    top_n=2
)

# 4. Display ranking
print("\n========== CANDIDATE JOB RANKING ==========\n")

for rank, result in enumerate(results, start=1):
    job_id = result["document_id"]

    print(f"Rank: {rank}")
    print(f"Job: {job_names[job_id]}")
    print(f"BM25 Score: {result['bm25_score']}")
    print("-" * 50)
