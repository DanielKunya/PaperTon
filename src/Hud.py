import pygame

from src.Client import Client
from src.Entity import Entity
from src.Paper import Paper


class Hud(Entity):
    def __init__(self, name, position):
        super().__init__(name, position)
        self.hand = None
        self.deliver = None

    def move(self, entities=None):
        pass

    def update(self, hand=None, deliver=None):
        self.hand = hand
        self.deliver = deliver

    def refresh_sprite(self):
        if self.name == "hand":
            if isinstance(self.hand, Paper):
                paper = self.hand

                if not paper.printed and not paper.signed and not paper.stamped:
                    self.surf = pygame.image.load('./assets/hand_paper.png')
                elif paper.printed and not paper.signed and not paper.stamped:
                    self.surf = pygame.image.load('./assets/hand_paper_printed.png')
                elif paper.printed and paper.signed and not paper.stamped:
                    self.surf = pygame.image.load('./assets/hand_paper_signed.png')
                elif paper.printed and not paper.signed and paper.stamped:
                    self.surf = pygame.image.load('./assets/hand_paper_stamped.png')
                elif paper.printed and paper.signed and paper.stamped:
                    self.surf = pygame.image.load('./assets/hand_paper_both.png')
            else:
                self.surf = pygame.image.load('./assets/hand.png')
        elif self.name == "deliver":
            if isinstance(self.deliver, Client):
                paper = self.deliver.paper

                if not paper.printed and not paper.signed and not paper.stamped:
                    self.surf = pygame.image.load('./assets/deliver_paper.png')
                elif paper.printed and not paper.signed and not paper.stamped:
                    self.surf = pygame.image.load('./assets/deliver_paper_printed.png')
                elif paper.printed and paper.signed and not paper.stamped:
                    self.surf = pygame.image.load('./assets/deliver_paper_signed.png')
                elif paper.printed and not paper.signed and paper.stamped:
                    self.surf = pygame.image.load('./assets/deliver_paper_stamped.png')
                elif paper.printed and paper.signed and paper.stamped:
                    self.surf = pygame.image.load('./assets/deliver_paper_both.png')
            else:
                self.surf = pygame.image.load('./assets/deliver.png')



