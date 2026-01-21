class CityGrid:
    def __init__(self, size):
        self.size = size
        self.buildings = []

    def add(self, building):
        self.buildings.append(building)