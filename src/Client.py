import random

import pygame

from src.Entity import Entity
from src.Paper import Paper

class Client(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        self.paper: Paper = Paper()
        self.paper.printed = True
        self.paper.signed = random.choice([True, False])
        self.paper.stamped = random.choice([True, False])

        self.sfx_correct = pygame.mixer.Sound('assets/sound/client_correct.mp3')
        self.sfx_wrong = pygame.mixer.Sound('assets/sound/client_wrong.mp3')

        self.sfx_correct.set_volume(0.3)
        self.sfx_wrong.set_volume(0.8)

    def check_order(self, paper: Paper):
        if self.paper.printed == paper.printed and self.paper.signed == paper.signed and self.paper.stamped == paper.stamped:
            self.sfx_correct.play()
            return True
        else:
            self.sfx_wrong.play()
            return False

    def move(self, entities=None):
        pass

    def refresh_sprite(self):
        pass
