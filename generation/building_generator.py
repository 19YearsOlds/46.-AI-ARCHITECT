from geometry.primitives import Block
from geometry.building import Building
import random

def generate():
    blocks = [
        Block(
            random.randit(10, 30),
            random.randit(10, 30),
            random.randit(50, 200)
        )
    ]
    return Building(blocks)