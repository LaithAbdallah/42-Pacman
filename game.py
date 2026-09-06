import pygame
from mazegenerator import MazeGenerator
from assets import GAME_IMAGES


def create_maze() -> list[list[int]]:

    maze = MazeGenerator((35, 20), False, (0, 0), (-1, -1), 0)
    cells = maze.maze

    return cells


def display_maze(window: pygame.Surface, maze: list[list[int]]):

    postion: dict = {}
    y = 96
    window.blit(GAME_IMAGES["background"])
    for row in maze:
        y += 32
        x = 416
        for clo in row:
            if clo != 0:
                postion[(x, y)] = 1
            window.blit(GAME_IMAGES[f"{clo}"], (x, y))
            x += 32
    return postion


y = 136
x = 424


def movement(window: pygame.Surface, maze: list[list[int]]):

    global x
    global y

    postions = display_maze(window, maze)

    window.blit(GAME_IMAGES["pacman"], (x, y))
    keys = pygame.key.get_pressed()

    if keys[pygame.K_UP] or keys[pygame.K_w]:
        if (y - 1) % 32 == 0:
            try:
                if postions[(x, y - 1)]:
                    pass

            except KeyError:
                y -= 1
        else:
            y -= 1

    elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
        if (y + 1) % 32 == 0:
            try:
                if postions[(x, y + 1)]:
                    pass
            except KeyError:
                y += 1
        else:
            y += 1

    elif keys[pygame.K_LEFT] or keys[pygame.K_a]:
        if (x - 1) % 32 == 0:
            try:
                if postions[(x - 1, y)]:
                    pass
            except KeyError:
                x -= 1
        else:
            x -= 1

    elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        if (x + 1) % 32 == 0:
            try:
                if postions[(x + 1, y)]:
                    pass
            except KeyError:
                x += 1
        else:
            x += 1
