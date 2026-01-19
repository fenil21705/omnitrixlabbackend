from app.utils.math_utils import (
    cosine_similarity,
    euclidean_distance,
    manhattan_distance
)

FEATURE_COLS = [
    "strength",
    "speed",
    "intelligence",
    "durability",
    "power",
    "combat"
]

METRIC_FN = {
    "cosine": cosine_similarity,
    "euclidean": euclidean_distance,
    "manhattan": manhattan_distance,
}


def compute_similarity(
    data_list: list,
    alien_id: str,
    metric: str = "cosine",
    top_k: int = 3
):
    if metric not in METRIC_FN:
        raise ValueError("Invalid similarity metric")

    # Find target
    target_row = next((row for row in data_list if row["id"] == alien_id), None)
    
    if not target_row:
        raise ValueError("Alien not found")

    target_vec = [float(target_row.get(f, 0)) for f in FEATURE_COLS]
    metric_fn = METRIC_FN[metric]

    results = []

    for row in data_list:
        if row["id"] == alien_id:
            continue

        vec = [float(row.get(f, 0)) for f in FEATURE_COLS]
        score = metric_fn(target_vec, vec)

        results.append({
            "id": row["id"],
            "display_name": row["display_name"],
            "original_name": row["original_name"],
            "image_url": row["image_url"],
            "score": round(score, 4),
            "stats": {f: float(row.get(f, 0)) for f in FEATURE_COLS}
        })


    # Sorting logic
    if metric == "cosine":
        # Higher score = more similar
        results.sort(key=lambda x: x["score"], reverse=True)
        opposite = results[-1] if results else None
        similar = results[:top_k]
    else:
        # Lower distance = more similar
        results.sort(key=lambda x: x["score"])
        similar = results[:top_k]
        opposite = results[-1] if results else None

    return {
        "query": alien_id,
        "metric": metric,
        "similar": similar,
        "opposite": opposite
    }
