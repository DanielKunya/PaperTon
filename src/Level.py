import sys
import pygame
from pygame import Rect
from src.Client import Client
from src.EntityMediator import EntityMediator
from src.Const import WIN_WIDTH, WIN_HEIGHT, COLOR_BLUE, COLOR_WHITE, PRINTED, SIGNED, STAMPED, LEVEL, TILE_SIZE, \
    DELIVERED
from src.EntityFactory import EntityFactory
from src.Hud import Hud
from src.Player import Player


class Level:
    def __init__(self, window, name, screen):
        self.window = window
        self.screen = screen
        self.name = name
        self.order_list = [Client("client", ((TILE_SIZE * 9) + 5, 0)) for _ in range(LEVEL[self.name])]

        self.entity_list = []
        self.entity_list.extend(EntityFactory.create_entity("room"))
        self.hud = [ent for ent in self.entity_list if isinstance(ent, Hud)]

        self.printer = next(ent for ent in self.entity_list if ent.name == "printer")
        self.pen = next(ent for ent in self.entity_list if ent.name == "pen")
        self.stamp = next(ent for ent in self.entity_list if ent.name == "stamp")
        self.player = EntityFactory.create_entity("player")
        self.entity_list.append(self.player)

        pygame.mixer.music.load(f"assets/sound/{self.name}_theme.mp3")
        pygame.mixer.music.set_volume(0.2)
        pygame.mixer.music.play(loops=-1)

    def run(self):
        clock = pygame.time.Clock()
        solid_etities = [e for e in self.entity_list if not isinstance(e, Player) and not e.name[0:6] == "ground"]
        while True:
            clock.tick(60)

            #Update hud
            self.hud[1].update(deliver=self.order_list[0])
            if len(self.player.hand) > 0:
                self.hud[0].update(hand=self.player.hand[0])
            else:
                self.hud[0].update(None, None)

            # Desenha um retângulo como fundo
            pygame.draw.rect(self.window, COLOR_BLUE, Rect(0, 0, WIN_WIDTH, WIN_HEIGHT))

            # Desenha as entidades
            for ent in self.entity_list:
                self.window.blit(source=ent.surf, dest=ent.rect)
                ent.refresh_sprite()
                if ent.name == "player":
                    ent.move(solid_etities)
                else:
                    ent.move()

            # Lê evento e fecha o sistema caso clique no X
            # ==================================================================================
            for event in pygame.event.get():

                if event.type == pygame.KEYDOWN:

                    # Botão de interação
                    if event.key == pygame.K_SPACE:

                        # Cria um campo de visão
                        vision = None
                        if self.player.direction == "north":
                            vision = Rect(self.player.rect.centerx, self.player.rect.top - 3, 2, 3)
                        elif self.player.direction == "south":
                            vision = Rect(self.player.rect.centerx, self.player.rect.bottom, 2, 3)
                        elif self.player.direction == "east":
                            vision = Rect(self.player.rect.right + 3, self.player.rect.centery, 3, 5)
                        elif self.player.direction == "west":
                            vision = Rect(self.player.rect.left - 3, self.player.rect.centery, 3, 5)

                        # Identifica o nome do objeto colidido com o campo de visão
                        # E toma uma ação baseada neste ‘item’
                        collided = self.entity_list[vision.collidelist(self.entity_list)]
                        if collided.name == "printer":
                            EntityMediator.verify_interaction(self.player, self.printer)
                        if collided.name == "table":
                            EntityMediator.verify_interaction(self.player, collided)
                        if collided.name == "pen":
                            EntityMediator.verify_interaction(self.player, self.pen)
                        if collided.name == "stamp":
                            EntityMediator.verify_interaction(self.player, self.stamp)
                        if collided.name == "trash":
                            EntityMediator.verify_interaction(self.player, collided)
                        if collided.name == "tray":
                            EntityMediator.verify_interaction(self.player, self.order_list[0])

                # Evento das Bancadas
                if event.type == PRINTED:
                    self.printer.print()
                    print("Imprimi")
                if event.type == SIGNED:
                    self.pen.sign()
                if event.type == STAMPED:
                    self.stamp.stamp()
                if event.type == DELIVERED:
                    self.order_list.pop(0)
                    if len(self.order_list) == 0:
                        self.__init__(self.window, f"level{int(self.name[-1]) + 1}" ,self.screen)


                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            # ==================================================================================

            scaled = pygame.transform.scale(self.window, self.screen.get_size())
            self.screen.blit(scaled, (0, 0))
            pygame.display.flip()
