from ml_engine.matching.semantic_output import save_semantic_results

results = [
    {
        "candidate": "Aarav Mehta",
        "job_title": "SAP ABAP Developer",
        "semantic_score": 0.7831
    },
    {
        "candidate": "Kabir Shah",
        "job_title": "SAP ABAP Developer",
        "semantic_score": 0.2860
    }
]

save_semantic_results(
    results,
    "dataset/results/semantic_results.json"
)