from ml_engine.matching.hybrid_candidate_ranking import (
    rank_candidates_hybrid
)

from ml_engine.llm.llm_pipeline import analyze_candidate


def run_jobfit_pipeline(resume_folder, jd_path):

    # Step 1: Rank all candidates
    ranked_candidates = rank_candidates_hybrid(
        resume_folder,
        jd_path
    )

    if not ranked_candidates:
        return {
            "status": "completed",
            "total_candidates": 0,
            "results": []
        }

    final_results = []

    # Step 2: Analyze each candidate
    for rank, candidate in enumerate(ranked_candidates, start=1):

        resume_data = candidate["resume_data"]
        jd_data = candidate["jd_data"]

        analysis = analyze_candidate(
            resume_data,
            jd_data,
            candidate
        )

        # Step 3: Combine ranking and analysis
        final_results.append({
            "rank": rank,
            "candidate": candidate["candidate"],
            "resume_file": candidate["resume_file"],
            "hybrid_score": candidate["hybrid_score"],
            "ranking": {
                key: value
                for key, value in candidate.items()
                if key.endswith("_score")
            },
            "analysis": analysis
        })

    return {
        "status": "completed",
        "total_candidates": len(final_results),
        "results": final_results
    }
