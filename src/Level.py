import random
import sys
import pygame
from pygame import Rect

from src.Client import Client
from src.EntityMediator import EntityMediator
from src.Const import WIN_WIDTH, WIN_HEIGHT, COLOR_BLUE, PRINTED, SIGNED, STAMPED, LEVEL, TILE_SIZE, \
    DELIVERED, UPDATE_CLIENT, MAXTIME, WIN, LOSE
from src.EntityFactory import EntityFactory
from src.Hud import Hud
from src.Player import Player
from src.Result import Result


class Level:
    def __init__(self, window, name, screen):
        self.window = window
        self.screen = screen
        self.name = name
        self.order_list = [Client("client", ((TILE_SIZE * 9) + 5, 0)) for _ in range(LEVEL[self.name])]
        self.running = True

        self.start_time = pygame.time.get_ticks()
        self.time = 0

        self.entity_list = []
        self.entity_list.extend(EntityFactory.create_entity(self.name))
        self.hud = [ent for ent in self.entity_list if isinstance(ent, Hud)]

        self.printer = next(ent for ent in self.entity_list if ent.name == "printer")
        self.pen = next(ent for ent in self.entity_list if ent.name == "pen")
        self.stamp = next(ent for ent in self.entity_list if ent.name == "stamp")
        self.player = EntityFactory.create_entity("player")
        self.entity_list.append(self.player)

        self.fade = False
        self.alpha = 255

        self.title = [e for e in self.entity_list if e.name == self.name]

        pygame.mixer.music.load(f"assets/sound/{self.name}_theme.mp3")
        pygame.mixer.music.set_volume(0.2)
        pygame.mixer.music.play(loops=-1)

    def run(self):
        win = True

        clock = pygame.time.Clock()
        solid_entities = [e for e in self.entity_list if not isinstance(e, Player) and not e.name[0:6] == "ground" and not e.name[0:5] == "level"]
        while self.running:
            clock.tick(60)

            #‘Update’ hud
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

                # Atualiza o ‘sprite’ do cliente, janela vazia ou não
                if ent.name == "client":
                    if self.order_list[0].paper.printed:
                        ent.surf = pygame.image.load('./assets/client.png').convert_alpha()
                    else:
                        ent.surf = pygame.image.load('./assets/client_empty.png').convert_alpha()
                if ent.name[0:4] == "time":
                    self.time = (pygame.time.get_ticks() - self.start_time) // 1000
                    if self.time <= MAXTIME[self.name]:
                        ent.surf = pygame.image.load(f'./assets/time_{10 - int(round(10*(self.time/MAXTIME[self.name]),0))}.png').convert_alpha()
                    elif self.running:
                        pygame.time.set_timer(LOSE,500, 1)
                        ent.surf = pygame.image.load('./assets/time_0.png').convert_alpha()
                        win = False
                        self.running = False

                # Realiza a movimentação das entidades
                if ent.name == "player":
                    ent.move(solid_entities)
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
                        if collided.name == "table_paper":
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
                if event.type == SIGNED:
                    self.pen.sign()
                if event.type == STAMPED:
                    self.stamp.stamp()
                if event.type == DELIVERED:
                    self.start_time = pygame.time.get_ticks()
                    pygame.time.set_timer(UPDATE_CLIENT, random.choice([1500, 2000]), loops=1)
                if event.type == UPDATE_CLIENT:
                    self.order_list.pop(0)
                    if len(self.order_list) == 0:
                        if self.name == "level3":
                            self.printer.sfx_print.stop()
                            pygame.mixer.music.stop()
                            self.running = False
                        else:
                            self.__init__(self.window, f"level{int(self.name[-1]) + 1}" ,self.screen)
                if event.type == WIN:
                    self.running = False
                    break


                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            # ==================================================================================

            if not self.fade:
                self.alpha = max(0, self.alpha - 1)
                self.title[0].surf.set_alpha(self.alpha)
                if self.alpha == 0:
                    self.fade = True

            scaled = pygame.transform.scale(self.window, self.screen.get_size())
            self.screen.blit(scaled, (0, 0))
            pygame.display.flip()

        self.printer.sfx_print.stop()
        pygame.mixer.music.stop()
        if win:
            Result(self.window, self.screen, win)

        else:
            Result(self.window, self.screen, win)