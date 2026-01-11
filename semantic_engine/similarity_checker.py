from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def compute_similarity(vec1, vec2) -> float:
    """
    Returns cosine similarity between two vectors.
    """

    if vec1 is None or vec2 is None:
        return 0.0

    vec1 = np.array(vec1).reshape(1, -1)
    vec2 = np.array(vec2).reshape(1, -1)

    return float(cosine_similarity(vec1, vec2)[0][0])
