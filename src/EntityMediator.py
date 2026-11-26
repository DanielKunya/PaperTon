import pygame
from src.Client import Client
from src.Const import DELIVERED
from src.Entity import Entity
from src.Paper import Paper
from src.Pen import Pen
from src.Player import Player
from src.Printer import Printer
from src.Stamp import Stamp


class EntityMediator:

    @staticmethod
    def verify_interaction(ent1: Player, ent2: Entity):
        player = ent1

        # Interação com a mesa
        # ==========================================================
        if isinstance(ent1, Player) and ent2.name == "table":
            if len(player.hand) > 0:
                if not player.hand[0].printed:
                    player.get_paper(Paper())
            else:
                player.get_paper(Paper())
        # ==========================================================

        # Interação com a impressora
        # ==========================================================
        if isinstance(ent1, Player) and isinstance(ent2, Printer):
            printer = ent2

            # Pega o papel impresso da impressora
            if len(player.hand) == 0 and len(printer.done) > 0:
                player.hand.append(printer.get_printed())
                player.sfx_paper.play()
            elif len(player.hand) >= 1:
                if player.hand[0].printed:
                    pass
                # Preenche a impressora com papel limpo
                elif len(printer.drawer) + len(printer.done) <= 10:
                    printer.fill(player.hand)
                    player.empty_hand()
        # ============================================================

        # Interação com a caneta
        # ============================================================
        if isinstance(ent1, Player) and isinstance(ent2, Pen):
            pen = ent2
            if 1 >= len(player.hand) > 0:
                if player.hand[0].printed and not player.hand[0].signed:
                    pen.fill(player.hand[0])
                    player.empty_hand()
                else:
                    pass
            elif len(player.hand) == 0 and len(pen.drawer) > 0:
                if pen.drawer[0].signed:
                    player.hand.append(pen.unfill())
                    player.sfx_paper.play()
        # ============================================================

        # Interação com o carimbo
        # ============================================================
        if isinstance(ent1, Player) and isinstance(ent2, Stamp):
            stamp = ent2
            if 1 >= len(player.hand) > 0:
                if player.hand[0].printed and not player.hand[0].stamped:
                    stamp.fill(player.hand[0])
                    player.empty_hand()
                else:
                    pass
            elif len(player.hand) == 0 and len(stamp.drawer) > 0:
                if stamp.drawer[0].stamped:
                    player.hand.append(stamp.unfill())
                    player.sfx_paper.play()
        # ============================================================

        # Interação com o cliente
        # ============================================================
        if isinstance(ent1, Player) and isinstance(ent2, Client):
            client = ent2
            if len(player.hand) == 1:
                if client.check_order(player.hand[0]):
                    player.empty_hand()
                    pygame.event.post(pygame.event.Event(DELIVERED))
            else:
                pass

        # ============================================================

        # Interação com a lixeira
        # ============================================================
        if isinstance(ent1, Player) and ent2.name == "trash":
            sfx_trash = pygame.mixer.Sound("./assets/sound/trash_dumping.mp3")
            sfx_trash.set_volume(0.5)

            if len(ent1.hand) > 0:
                sfx_trash.play()
                ent1.empty_hand()

        # ============================================================

    @staticmethod
    def verify_collision(entity_list: list[Entity]):
        for i, entity in range(len(entity_list)):
            entity1 = entity_list[i]
            for j in range(i + 1, len(entity_list)):
                entity2 = entity_list[j]
                pass
