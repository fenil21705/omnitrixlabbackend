import random
from app.utils.math_utils import euclidean_distance, mean_vector

DEFAULT_FEATURES = [
    "strength",
    "speed",
    "intelligence",
    "durability",
    "power",
    "combat"
]

def run_kmeans(df, features, k):
    # 'df' is now a list of dicts (pure python)
    data = []
    
    # Extract feature vectors
    for row in df:
        vec = [row.get(f, 0.0) for f in features]
        data.append(vec)
        
    n_samples = len(data)
    if n_samples < k:
        k = n_samples
        
    # Initialize Random Centroids
    centroids = random.sample(data, k)
    
    # Labels for each point
    labels = [-1] * n_samples
    
    # Iterate
    max_iter = 100
    for _ in range(max_iter):
        changes = 0
        
        # Assignment Step
        new_clusters = [[] for _ in range(k)]
        for i, point in enumerate(data):
            # Find nearest centroid
            min_dist = float('inf')
            best_cluster = 0
            
            for c_idx, centroid in enumerate(centroids):
                dist = euclidean_distance(point, centroid)
                if dist < min_dist:
                    min_dist = dist
                    best_cluster = c_idx
            
            if labels[i] != best_cluster:
                labels[i] = best_cluster
                changes += 1
            
            new_clusters[best_cluster].append(point)
            
        # Update Step (Mean)
        new_centroids = []
        for cluster_points in new_clusters:
            if cluster_points:
                new_centroids.append(mean_vector(cluster_points))
            else:
                # Re-init empty cluster with random point to avoid collapse
                new_centroids.append(random.choice(data))
                
        centroids = new_centroids
        
        if changes == 0:
            break
            
    # Format Result
    clusters = {}
    
    # Since labels align with 'df' indices
    for i, label in enumerate(labels):
        if label not in clusters:
            clusters[label] = {
                "cluster_id": label,
                "size": 0,
                "aliens": []
            }
        
        row = df[i]
        clusters[label]["size"] += 1
        clusters[label]["aliens"].append({
            "id": row["id"],
            "display_name": row["display_name"],
            "original_name": row["original_name"],
            "image_url": row["image_url"],
            "stats": {f: row[f] for f in features}
        })
        
    return {
        "algorithm": "kmeans (custom)",
        "k": k,
        "features": features,
        "clusters": list(clusters.values())
    }
