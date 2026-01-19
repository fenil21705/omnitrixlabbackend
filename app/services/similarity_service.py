import numpy as np
import pandas as pd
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
    df: pd.DataFrame,
    alien_id: str,
    metric: str = "cosine",
    top_k: int = 3
):
    if metric not in METRIC_FN:
        raise ValueError("Invalid similarity metric")

    df = df.copy()

    # Ensure numeric + no NaN
    df[FEATURE_COLS] = df[FEATURE_COLS].fillna(0).astype(float)

    target_row = df[df["id"] == alien_id]
    if target_row.empty:
        raise ValueError("Alien not found")

    target_vec = target_row[FEATURE_COLS].values[0]
    metric_fn = METRIC_FN[metric]

    results = []

    for _, row in df.iterrows():
        if row["id"] == alien_id:
            continue

        vec = row[FEATURE_COLS].values
        score = metric_fn(target_vec, vec)

        results.append({
    "id": row["id"],
    "display_name": row["display_name"],
    "original_name": row["original_name"],
    "image_url": row["image_url"],
    "score": round(score, 4),
    "stats": {
        "strength": row["strength"],
        "speed": row["speed"],
        "intelligence": row["intelligence"],
        "durability": row["durability"],
        "power": row["power"],
        "combat": row["combat"],
    }
})


    # Sorting logic
    if metric == "cosine":
        results.sort(key=lambda x: x["score"], reverse=True)
        opposite = results[-1]
        similar = results[:top_k]
    else:
        results.sort(key=lambda x: x["score"])
        similar = results[:top_k]
        opposite = results[-1]

    return {
        "query": alien_id,
        "metric": metric,
        "similar": similar,
        "opposite": opposite
    }
