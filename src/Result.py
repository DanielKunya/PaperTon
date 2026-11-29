import sys

import pygame

from src.Const import WIN_WIDTH, WIN_HEIGHT
from src.Tile import Tile


class Result:
    def __init__(self, window, screen, win):
        self.win = win
        self.window = window
        self.screen = screen
        self.name = "win" if win else "gameover"
        self.tile = Tile(self.name, ((WIN_WIDTH/2)-(60 if win else 70), (WIN_HEIGHT/2)-30))
        self.window.fill((0,0,0))
        self.screen.fill((0,0,0))
        self.running = True

        while self.running:

            self.results_text(9, "Press ESC key to return", (255, 255, 255), ((WIN_WIDTH/2)-80, (WIN_HEIGHT/2)+30))
            self.window.blit(source=self.tile.surf, dest=self.tile.rect)
            scaled = pygame.transform.scale(self.window, self.screen.get_size())
            self.screen.blit(scaled, ((WIN_WIDTH/2)-20, (WIN_HEIGHT/2)-20))
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

    def results_text(self, text_size: int, text: str, text_color: tuple, text_pos: tuple):
        text_font = pygame.font.SysFont(name="liberationmono", size=text_size)
        text_surf = text_font.render(text, False, text_color).convert_alpha()
        text_rect = text_surf.get_rect(left=text_pos[0], top=text_pos[1])
        self.window.blit(source=text_surf, dest=text_rect)