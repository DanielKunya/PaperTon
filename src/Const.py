# Display
import pygame

WIN_WIDTH = 240
WIN_HEIGHT = 160
TILE_SIZE = 16
SCALE = 5

# Movement
SPEED = 1

#
LEVEL = {
    "level1": 3,
    "level2": 5,
    "level3": 10,
}

# Colors
COLOR_BLUE = (70, 183, 213)
COLOR_RED = (255, 0, 0)
COLOR_WHITE = (255, 255, 255)

# Events
PRINTED = pygame.event.custom_type()
STAMPED = pygame.event.custom_type()
SIGNED = pygame.event.custom_type()
GET_PAPER = pygame.event.custom_type()
DELIVERED = pygame.event.custom_type()
