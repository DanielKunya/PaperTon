from src.Entity import Entity


class Tile(Entity):
    def __init__(self, name, position):
        super().__init__(name, position)

    def move(self, entities=None):
        pass

    def refresh_sprite(self):
        pass