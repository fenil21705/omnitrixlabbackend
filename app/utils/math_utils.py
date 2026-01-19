import math

def dot_product(v1, v2):
    return sum(x * y for x, y in zip(v1, v2))

def magnitude(v):
    return math.sqrt(sum(x**2 for x in v))

def cosine_similarity(v1, v2):
    mag1 = magnitude(v1)
    mag2 = magnitude(v2)
    if mag1 == 0 or mag2 == 0:
        return 0.0
    return dot_product(v1, v2) / (mag1 * mag2)

def euclidean_distance(v1, v2):
    return math.sqrt(sum((x - y)**2 for x, y in zip(v1, v2)))

def manhattan_distance(v1, v2):
    return sum(abs(x - y) for x, y in zip(v1, v2))

def subtract_vectors(v1, v2):
    return [x - y for x, y in zip(v1, v2)]

def add_vectors(v1, v2):
    return [x + y for x, y in zip(v1, v2)]

def scalar_multiply(scalar, v):
    return [scalar * x for x in v]

def mean_vector(vectors):
    if not vectors:
        return []
    n = len(vectors)
    dim = len(vectors[0])
    sums = [0.0] * dim
    for v in vectors:
        for i, val in enumerate(v):
            sums[i] += val
    return [s / n for s in sums]

def matrix_multiply_vector(matrix, vector):
    # vector is treated as column vector
    # matrix is list of rows
    return [dot_product(row, vector) for row in matrix]

def transpose_matrix(matrix):
    return list(map(list, zip(*matrix)))

def covariance_matrix(data):
    # data is list of vectors (rows)
    n = len(data)
    if n <= 1:
        return [[0.0]*len(data[0]) for _ in range(len(data[0]))]
    
    # Verify all rows have same length
    dim = len(data[0])
    
    # Compute mean (already centered passed in? usually assume yes, but let's check)
    # The PCA code will center the data first.
    cov = [[0.0] * dim for _ in range(dim)]
    
    for v in data:
        for i in range(dim):
            for j in range(dim):
                cov[i][j] += v[i] * v[j]
                
    for i in range(dim):
        for j in range(dim):
            cov[i][j] /= (n - 1)
            
    return cov

def jacobi_eigenvalue_algorithm(matrix, max_iterations=100, tolerance=1e-5):
    # Solves Eigenvalues and Eigenvectors for symmetric matrix (Covariance)
    n = len(matrix)
    V = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    A = [row[:] for row in matrix] # Copy
    
    for _ in range(max_iterations):
        # Find pivot (max off-diagonal element)
        pivot = 0.0
        p, q = 0, 1
        for i in range(n):
            for j in range(i + 1, n):
                if abs(A[i][j]) > abs(pivot):
                    pivot = A[i][j]
                    p, q = i, j
                    
        if abs(pivot) < tolerance:
            break
            
        # Calculate rotation angle
        theta = 0.0
        if A[q][q] == A[p][p]:
            theta = math.pi / 4
        else:
            theta = 0.5 * math.atan((2 * A[p][q]) / (A[q][q] - A[p][p]))
            
        c = math.cos(theta)
        s = math.sin(theta)
        
        # Update A
        app = c*c*A[p][p] - 2*s*c*A[p][q] + s*s*A[q][q]
        aqq = s*s*A[p][p] + 2*s*c*A[p][q] + c*c*A[q][q]
        
        A[p][q] = 0.0
        A[q][p] = 0.0
        
        A[p][p] = app
        A[q][q] = aqq
        
        for i in range(n):
            if i != p and i != q:
                a_ip = A[i][p]
                a_iq = A[i][q]
                A[i][p] = c*a_ip - s*a_iq
                A[p][i] = A[i][p]
                A[i][q] = s*a_ip + c*a_iq
                A[q][i] = A[i][q]
                
        # Update V (Eigenvectors)
        for i in range(n):
            v_ip = V[i][p]
            v_iq = V[i][q]
            V[i][p] = c*v_ip - s*v_iq
            V[i][q] = s*v_ip + c*v_iq
            
    # Extract eigenvalues (diagonal of A)
    eigenvalues = [A[i][i] for i in range(n)]
    # Eigenvectors are columns of V
    eigenvectors = transpose_matrix(V)
    
    return eigenvalues, eigenvectors
