
def create_retrieval_output(results, document_names):
    ranked_results = []

    for rank, result in enumerate(results, start=1):
        document_id = result["document_id"]

        ranked_results.append({
            "rank": rank,
            "document_name": document_names[document_id],
            "bm25_score": result["bm25_score"]
        })

    return {
        "total_results": len(ranked_results),
        "ranked_results": ranked_results
    }
