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
