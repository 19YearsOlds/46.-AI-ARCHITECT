from geometry.city_grid import CityGrid
from generation.building_generator import generate

def generate_city(n):
    city = CityGrid(n)
    for _ in range(n):
        city.add(generate())
    return city