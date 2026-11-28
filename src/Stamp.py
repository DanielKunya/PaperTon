import pygame

from src.Const import STAMPED
from src.Entity import Entity
from src.Paper import Paper


class Stamp(Entity):
    def __init__(self, name, position):
        super().__init__(name, position)
        self.drawer = []
        self.sfx_stamp = pygame.mixer.Sound('./assets/sound/stamp_stamping.mp3')
        self.sfx_stamp.set_volume(0.8)


    def fill(self, paper: Paper):
        if paper.printed and not paper.stamped and len(self.drawer) == 0:
            self.drawer.append(paper)
            pygame.time.set_timer(STAMPED, 1000, loops=1)
            self.sfx_stamp.play()

    def stamp(self):
        self.drawer[0].stamped = True

    # Caso a caneta tenha um papel em cima, ele pega o papel
    def unfill(self):
        if len(self.drawer) > 0:
            copy = self.drawer.copy()
            self.drawer.clear()
            return copy[0]
        return None

    def refresh_sprite(self):
        if len(self.drawer) == 0:
            self.surf = pygame.image.load("./assets/stamp.png")
        elif not self.drawer[0].stamped and not self.drawer[0].signed:
            self.surf = pygame.image.load("./assets/stamp_paper.png")
        elif self.drawer[0].stamped and not self.drawer[0].signed:
            self.surf = pygame.image.load("./assets/stamp_stamped.png")
        elif not self.drawer[0].stamped and self.drawer[0].signed:
            self.surf = pygame.image.load("./assets/stamp_signed.png")
        elif self.drawer[0].stamped and self.drawer[0].signed:
            self.surf = pygame.image.load("./assets/stamp_both.png")

    def move(self, entities=None):
        pass
