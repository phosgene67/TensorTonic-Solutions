
def cosine_similarity(a: list, b: list) -> float:
    A = np.asarray(a, dtype=float)
    B = np.asarray(b, dtype=float)
    if A.shape != B.shape:
        raise ValueError(
            f"Input vectors must have the same shape, got {A.shape} and"
            f" {B.shape}."
        )

    denom = np.linalg.norm(A) * np.linalg.norm(B)
    if denom == 0:
        return 0.0
    return float(np.dot(A, B) / denom)  
    # Write code here
    pass