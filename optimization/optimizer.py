def select(candidates):
    return max(candidates, key=lambda x: x["score"])