import pygame
from src.Entity import Entity
from src.Const import PRINTED
from src.Paper import Paper


class Printer(Entity):
    def __init__(self, name, position):
        super().__init__(name, position)
        self.drawer = []
        self.done = []
        self.timers = []
        self.sfx_print = pygame.mixer.Sound("assets/sound/printer_running.mp3")
        self.sfx_print.set_volume(1)  # valor entre 0.0 e 1.0


    def fill(self, pack):
        print("preenchi")
        self.drawer.extend(pack)
        inicio = max([pygame.time.get_ticks(), *self.timers[-1:]])
        self.timers.append(inicio + 3000)
        if not self.sfx_print.get_num_channels():
            self.sfx_print.play(loops=-1)
        self.refresh_sprite()


    def print(self):
        self.drawer.pop()
        self.done.append(Paper(printed=True))
        self.refresh_sprite()

    def get_printed(self):
        self.done.pop()
        self.refresh_sprite()
        return Paper(printed=True)

    def refresh_sprite(self):
        if len(self.drawer) == 0 and len(self.done) == 0:
            self.surf = pygame.image.load("./assets/printer.png")
            self.sfx_print.stop()
        elif len(self.drawer) > 0 and len(self.done) == 0:
            self.surf = pygame.image.load("./assets/printer_drawer.png")
        elif len(self.drawer) == 0 and len(self.done) > 0:
            self.surf = pygame.image.load("./assets/printer_done.png")
            self.sfx_print.stop()
        elif len(self.drawer) > 0 and len(self.done) > 0:
            self.surf = pygame.image.load("./assets/printer_both.png")

        if self.timers and pygame.time.get_ticks() >= self.timers[0]:
            self.timers.pop(0)
            pygame.event.post(pygame.event.Event(PRINTED))

    def move(self, entities=None):
        pass
