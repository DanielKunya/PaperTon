import sys
import pygame
from src.Const import WIN_WIDTH, WIN_HEIGHT, SCALE
from src.EntityFactory import EntityFactory
from src.Level import Level


class Game:
    def __init__(self):
        # Inicia a página e ajusta o tamanho da janela
        pygame.init()
        self.screen = pygame.display.set_mode((WIN_WIDTH * SCALE, WIN_HEIGHT * SCALE))
        self.window = pygame.Surface((WIN_WIDTH, WIN_HEIGHT))
        self.entity_list = EntityFactory.create_entity("menu")
        self.select = True

    def run(self):
        while True:
            self.screen.fill((0, 0, 0))
            self.window.fill((0, 0, 0))



            for ent in self.entity_list:
                self.window.blit(source=ent.surf, dest=ent.rect)
            # Menu


            scaled = pygame.transform.scale(self.window, self.screen.get_size())
            self.screen.blit(scaled, (0, 0))

            self.menu_text(30, "←↑→↓ - Move", (255, 255, 255),
                           (20, self.screen.get_size()[1] - 160))
            self.menu_text(30, "Space - Interact", (255, 255, 255),
                           (20, self.screen.get_size()[1] - 130))
            self.menu_text(30, "Get papers on the table and fill the printer", (255, 255, 255),
                           (20, self.screen.get_size()[1] - 100))
            self.menu_text(30, "After printed, you can sign and stamp", (255, 255, 255),
                           (20, self.screen.get_size()[1] - 70))
            self.menu_text(30, "Your goal is on the left bottom, deliver before time is over", (255, 255, 255),
                           (20, self.screen.get_size()[1] - 40))

            pygame.display.flip()

            # Lê os eventos e encerra o sistema caso clique no X
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN or event.key == pygame.K_UP:
                        if not self.select:
                            self.entity_list[1].surf = pygame.image.load("./assets/play_selected.png").convert_alpha()
                            self.entity_list[2].surf = pygame.image.load("./assets/quit.png").convert_alpha()
                            self.select = True
                        else:
                            self.entity_list[1].surf = pygame.image.load("./assets/play.png").convert_alpha()
                            self.entity_list[2].surf = pygame.image.load("./assets/quit_selected.png").convert_alpha()
                            self.select = False

                    if event.key == pygame.K_SPACE:
                        # Chama o level
                        if self.select:
                            level = Level(self.window, "level1", self.screen)
                            level.run()
                        else:
                            pygame.quit()
                            sys.exit()


                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

    def menu_text(self, text_size: int, text: str, text_color: tuple, text_pos: tuple):
        text_font = pygame.font.SysFont(name="liberationmono", size=text_size)
        text_surf = text_font.render(text, False, text_color).convert_alpha()
        text_rect = text_surf.get_rect(left=text_pos[0], top=text_pos[1])
        self.screen.blit(source=text_surf, dest=text_rect)