import pygame
from src.Const import SPEED, WIN_WIDTH, WIN_HEIGHT
from src.Entity import Entity
from src.Paper import Paper


class Player(Entity):
    def __init__(self, name, position):
        super().__init__(name, position)
        self.hand = []
        self.direction = "south"
        self.sfx_paper = pygame.mixer.Sound("./assets/sound/paper_get.mp3")
        self.sfx_paper.set_volume(1)

    def get_paper(self, paper: Paper):
        if paper.signed or paper.stamped or paper.printed:
            if len(self.hand) == 0:
                self.hand.append(paper)
                self.sfx_paper.play()
        elif len(self.hand) == 0:
            self.hand.append(paper)
            self.sfx_paper.play()

    def empty_hand(self):
        self.hand = []

    def move(self, entities=None):
        pressed_key = pygame.key.get_pressed()
        if pressed_key[pygame.K_RIGHT] and self.rect.right < WIN_WIDTH:
            self.direction = "east"
            self.rect.centerx += SPEED
        if pressed_key[pygame.K_LEFT] and self.rect.left > 0:
            self.direction = "west"
            self.rect.centerx -= SPEED
        if pressed_key[pygame.K_UP] and self.rect.top > 0:
            self.direction = "north"
            self.rect.centery -= SPEED
        if pressed_key[pygame.K_DOWN] and self.rect.bottom < WIN_HEIGHT:
            self.direction = "south"

            self.rect.centery += SPEED
        self.collision(entities)
        pass

    def collision(self, entities):
        for ent in entities:
            if ent is self or not self.rect.colliderect(ent.rect):
                continue

            overlap_left = self.rect.right - ent.rect.left
            overlap_right = ent.rect.right - self.rect.left
            overlap_top = self.rect.bottom - ent.rect.top
            overlap_bottom = ent.rect.bottom - self.rect.top

            min_overlap = min(overlap_left, overlap_right, overlap_top, overlap_bottom)

            if min_overlap == overlap_left:
                self.rect.right = ent.rect.left
            elif min_overlap == overlap_right:
                self.rect.left = ent.rect.right
            elif min_overlap == overlap_top:
                self.rect.bottom = ent.rect.top
            elif min_overlap == overlap_bottom:
                self.rect.top = ent.rect.bottom

    def refresh_sprite(self):
        if self.direction == "south":
            self.surf = pygame.image.load('./assets/player_south.png').convert_alpha()
        elif self.direction == "north":
            self.surf = pygame.image.load('./assets/player_north.png').convert_alpha()
        elif self.direction == "east":
            self.surf = pygame.image.load('./assets/player_east.png').convert_alpha()
        elif self.direction == "west":
            self.surf = pygame.image.load('./assets/player_west.png').convert_alpha()