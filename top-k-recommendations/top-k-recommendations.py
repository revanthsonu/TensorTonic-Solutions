import heapq

def top_k_recommendations(scores: list, rated_indices: list, k: int) -> list:
    """
    Returns the highest-scoring unrated item indices.
    """
    # Write code here
    if k <= 0:
        return []

    rated = set(rated_indices)
    cand = (i for i in range(len(scores)) if i not in rated)
    return heapq.nlargest(k, cand, key=lambda i:(scores[i],-i))