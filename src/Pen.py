import pygame
from src.Const import SIGNED
from src.Entity import Entity
from src.Paper import Paper


class Pen(Entity):
    def __init__(self, name, position):
        super().__init__(name, position)
        self.drawer = []
        self.sfx_sign = pygame.mixer.Sound("./assets/sound/pen_signing.mp3")
        self.sfx_sign.set_volume(0.8)

    def fill(self, paper: Paper):
        if paper.printed and not paper.signed and len(self.drawer) == 0:
            self.drawer.append(paper)
            pygame.time.set_timer(SIGNED, 1000, loops=1)
            self.sfx_sign.play()

    def sign(self):
        self.drawer[0].signed = True

    # Caso a caneta tenha um papel em cima, ele pega o papel
    def unfill(self):
        if len(self.drawer) > 0:
            copy = self.drawer.copy()
            self.drawer.clear()
            return copy[0]
        return None

    def refresh_sprite(self):
        if len(self.drawer) == 0:
            self.surf = pygame.image.load("./assets/pen.png")
        elif not self.drawer[0].signed and not self.drawer[0].stamped:
            self.surf = pygame.image.load("./assets/pen_paper.png")
        elif self.drawer[0].signed and not self.drawer[0].stamped:
            self.surf = pygame.image.load("./assets/pen_signed.png")
        elif not self.drawer[0].signed and self.drawer[0].stamped:
            self.surf = pygame.image.load("./assets/pen_stamped.png")
        elif self.drawer[0].signed and self.drawer[0].stamped:
            self.surf = pygame.image.load("./assets/pen_both.png")

    def move(self, entities=None):
        pass
