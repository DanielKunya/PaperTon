from src.Const import WIN_WIDTH, WIN_HEIGHT, TILE_SIZE
from src.Hud import Hud
from src.Pen import Pen
from src.Player import Player
from src.Printer import Printer
from src.Stamp import Stamp
from src.Tile import Tile


class EntityFactory:

    @staticmethod
    def create_entity(name):
        match name:
            case "player":
                return Player("player", (WIN_WIDTH // 2, WIN_HEIGHT // 2))
            case s if s[0:5] == "level":
                room = []
                room_width: int = WIN_WIDTH // TILE_SIZE
                room_height: int = WIN_HEIGHT // TILE_SIZE
                for j in range(room_height):
                    for i in range(room_width):
                        position = (i * TILE_SIZE, j * TILE_SIZE)

                        #Cantos esquerdo e diretito da tela
                        if j < 6 and i == 3:
                            room.append(Tile("out_left", position))
                        elif j < 6 and i == 11:
                            room.append(Tile("out_right", position))

                        #Linha da parede e Janela
                        elif j == 0:
                            if i == 4 or i == 10:
                                room.append(Tile("wall", position))
                            elif 5 <= i <= 9 and i != 7:
                                room.append(Tile("window", position))
                            elif i == 7:
                                room.append(Tile("client", position))
                            else:
                                room.append(Tile("out", position))

                        #Linha da Mesa
                        elif j == 1:
                            if i == 5:
                                room.append(Printer("printer", position))
                            elif i ==  6:
                                room.append(Tile("table_paper", position))
                            elif i == 7:
                                room.append(Tile("tray", position))
                            elif i == 8:
                                room.append(Pen("pen", position))
                            elif i == 9:
                                room.append(Stamp("stamp", position))
                            elif i == 4:
                                room.append(Tile("table_left", position))
                            elif i == 10:
                                room.append(Tile("table_right", position))
                            elif 3<= i <= 11:
                                room.append(Tile("table", position))
                            else:
                                room.append(Tile("out", position))


                        #Ground
                        elif 2 <= j <= 5 and 4 <= i <= 10:
                            if j == 2 and 5 <= i <= 9:
                                room.append(Tile("ground_top", position))
                            elif j == 2 and i == 4 :
                                room.append(Tile("ground_top_left", position))
                            elif j == 2 and i == 10 :
                                room.append(Tile("ground_top_right", position))
                            elif i == 4 and not j == 4:
                                room.append(Tile("ground_left", position))
                            elif i == 4 and j == 4:
                                room.append(Tile("trash", position))
                            elif i == 10:
                                room.append(Tile("ground_right", position))
                            else:
                                room.append(Tile("ground", position))
                        elif j == 6 and i == 3:
                            room.append(Tile("out_bottom_left", position))
                        elif j == 6 and i == 11:
                            room.append(Tile("out_bottom_right", position))
                        elif j == 6 and 4 <= i <= 10:
                            room.append(Tile("out_bottom", position))
                        else:
                            room.append(Tile("out", position))


                room.append(Tile(name,((WIN_WIDTH/2)-30, (WIN_HEIGHT/2)-30)))
                room.append(Hud("hand", (TILE_SIZE * 4, (TILE_SIZE * 6) + 5)))
                room.append(Hud("deliver", (TILE_SIZE * 10, (TILE_SIZE * 6) + 5)))
                room.append(Tile("time_10", (TILE_SIZE * 5.5, (TILE_SIZE * 6) + 5)))
                return room

            case "menu":
                menu = []
                menu.append(Tile("title", (78, WIN_HEIGHT*0.3)))
                menu.append(Tile("play_selected", (100, WIN_HEIGHT*0.5)))
                menu.append(Tile("quit", (100, WIN_HEIGHT*0.6)))
                return menu


        return None
