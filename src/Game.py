import sys
import pygame


from src.Const import WIN_WIDTH, WIN_HEIGHT, SCALE
from src.Level import Level


class Game:
    def __init__(self):
        # Inicia a página e ajusta o tamanho da janela
        pygame.init()
        self.screen = pygame.display.set_mode((WIN_WIDTH * SCALE, WIN_HEIGHT * SCALE))
        self.window = pygame.Surface((WIN_WIDTH, WIN_HEIGHT))

    def run(self):
        while True:
            # Chama o level
            level = Level(self.window, "level1", self.screen)
            level.run()

            # Lê os eventos e encerra o sistema caso clique no X
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
