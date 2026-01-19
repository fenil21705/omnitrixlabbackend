from app.core.data_loader import load_data
from app.utils.math_utils import mean_vector, covariance_matrix, jacobi_eigenvalue_algorithm, dot_product

def project_2d(features):
    data_list, _ = load_data()
    
    # 1. Extract Data Matrix X
    X = []
    for row in data_list:
        vec = [row.get(f, 0.0) for f in features]
        X.append(vec)
        
    if not X:
        return []

    # 2. Compute Mean & Center Data
    mean = mean_vector(X)
    X_centered = []
    for vec in X:
        centered_vec = [x - m for x, m in zip(vec, mean)]
        X_centered.append(centered_vec)
        
    # 3. Compute Covariance Matrix (D x D)
    cov = covariance_matrix(X_centered)
    
    # 4. Compute Eigenvalues & Eigenvectors
    eigenvalues, eigenvectors = jacobi_eigenvalue_algorithm(cov)
    
    # 5. Sort by Eigenvalue (Descending)
    # Pair them up
    eig_pairs = [(eigenvalues[i], eigenvectors[i]) for i in range(len(eigenvalues))]
    eig_pairs.sort(key=lambda x: x[0], reverse=True)
    
    # 6. Select Top 2 Eigenvectors (W)
    # top_vecs is list of vectors [v1, v2]
    top_vecs = [eig_pairs[0][1], eig_pairs[1][1]]
    
    # 7. Project: Final = X_centered DOT W
    # Note: X_centered is (N x D), W is (D x 2) (effectively, if we transpose top_vecs)
    
    points = []
    for i, row in enumerate(data_list):
        vec = X_centered[i]
        
        # Project onto PC1 and PC2
        x_coord = dot_product(vec, top_vecs[0])
        y_coord = dot_product(vec, top_vecs[1])
        
        points.append({
            "id": row["id"],
            "display_name": row["display_name"],
            "x": round(x_coord, 3),
            "y": round(y_coord, 3)
        })

    return points
