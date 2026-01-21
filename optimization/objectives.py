def score(safety, energy, carbon):
    return safety * 0.4 + (1 - energy) * 0.3 + (1 - carbon) * 0.3