import pandas as pd
from sklearn.cluster import KMeans

DEFAULT_FEATURES = [
    "strength",
    "speed",
    "intelligence",
    "durability",
    "power",
    "combat"
]


def run_kmeans(
    df: pd.DataFrame,
    features: list[str],
    k: int
):
    # Defensive copy
    df = df.copy()

    # Ensure features exist
    missing = [f for f in features if f not in df.columns]
    if missing:
        raise ValueError(f"Missing features: {missing}")

    # Clean data
    df[features] = df[features].fillna(0).astype(float)

    # Fit KMeans
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init="auto"
    )

    df["cluster"] = model.fit_predict(df[features])

    clusters = {}

    for cluster_id in sorted(df["cluster"].unique()):
        cluster_df = df[df["cluster"] == cluster_id]

        clusters[int(cluster_id)] = {
            "cluster_id": int(cluster_id),
            "size": len(cluster_df),
            "aliens": [
                {
                    "id": row["id"],
                    "display_name": row["display_name"],
                    "original_name": row["original_name"],
                    "image_url": row["image_url"],
                    "stats": {
                        f: float(row[f]) for f in features
                    }
                }
                for _, row in cluster_df.iterrows()
            ]
        }

    return {
        "algorithm": "kmeans",
        "k": k,
        "features": features,
        "clusters": list(clusters.values())
    }
