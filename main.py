from generation.city_generator import generate_city
from environment.sunlight import solar_gain
from engineering.structural import stress
from engineering.safety import is_safe
from optimization.objectives import score
from optimization.optimizer import select
from explainability.design_rationale import explain

city = generate_city(5)
candidates = []

for b in city.buildings:
    height = b.blocks[0].height
    solar = solar_gain(height)
    s = stress(height, 2.0)
    safe = is_safe(s)

    candidate = {
        "building": b,
        "score": score(
            safety=1 if safe else 0,
            energy=solar,
            carbon=0.3
        )
    }
    candidates.append(candidate)

best = select(candidates)
print(explain(best))