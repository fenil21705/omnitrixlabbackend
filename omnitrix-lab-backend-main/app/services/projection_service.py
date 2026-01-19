import numpy as np
from sklearn.decomposition import PCA
from app.core.data_loader import load_data

def project_2d(features):
    df, _ = load_data()
    X = df[features].values

    pca = PCA(n_components=2)
    coords = pca.fit_transform(X)

    points = []
    for i, row in df.iterrows():
        points.append({
            "id": row["id"],
            "display_name": row["display_name"],
            "x": round(coords[i, 0], 3),
            "y": round(coords[i, 1], 3)
        })

    return points
