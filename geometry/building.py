from geometry.primitives import Block

class Building:
    def __init__(self, blocks):
        self.blocks = blocks

    def volume(self):
        return sum(b.width * b.depth * b.height for b in self.blocks)