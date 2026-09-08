import pygame
from mazegenerator import MazeGenerator
from assets import GAME_IMAGES


def create_maze() -> list[list[int]]:

    maze = MazeGenerator((35, 20), False, (0, 0), (-1, -1), 0)
    cells = maze.maze

    return cells

def get_available_cells(cells: list[list[int]]) -> list[list[int]]:

    available = []
    open_walls = {
        0: [1, 1, 1, 1], 1: [0, 1, 1, 1], 2: [1, 0, 1, 1], 3: [0, 0, 1, 1],
        4: [1, 1, 0, 1], 5: [0, 1, 0, 1], 6: [1, 0, 0, 1], 7: [0, 0, 0, 1],
        8: [1, 1, 1, 0], 9: [0, 1, 1, 0], 10: [1, 0, 1, 0], 11: [0, 0, 1, 0],
        12: [1, 1, 0, 0], 13: [0, 1, 0, 0], 14: [1, 0, 0, 0], 15: [0, 0, 0, 0]
    }

    for row in cells:
        for cell in row:
            available.append(open_walls[cell])

    return available


def display_maze(window: pygame.Surface, maze: list[list[int]]) -> None:

    y = 96
    for row in maze:
        y += 32
        x = 416
        for clo in row:
            window.blit(GAME_IMAGES[f"{clo}"], (x, y))
            x += 32


def draw_pacman(window: pygame.Surface, idx: int, x: int, y: int) -> None:

    pacman = ["pacman_up", "pacman_down", "pacman_left", "pacman_right"]
    window.blit(GAME_IMAGES[pacman[idx]], (x, y))


def movement(window: pygame.Surface, maze: list[list[int]],
             x: int, y: int) -> tuple[int, int, bool]:

    speed = 32
    running = True

    display_maze(window, maze)
    available = get_available_cells(maze)
    row = (y - 128) // 32
    column = (x - 416) // 32
    idx = row * 35 + column

    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:

            if event.key in (pygame.K_UP, pygame.K_w) and y > 128:

                if available[idx][0]:
                    draw_pacman(window, 0, x, y)
                    y -= speed

            elif event.key in (pygame.K_DOWN, pygame.K_s) and y < 768 - speed:

                if available[idx][2]:
                    draw_pacman(window, 1, x, y)
                    y += speed

            elif event.key in (pygame.K_LEFT, pygame.K_a) and x > 416:

                if available[idx][3]:
                    draw_pacman(window, 2, x, y)
                    x -= speed

            elif event.key in (pygame.K_RIGHT, pygame.K_d) and x < 1536 - speed:

                if available[idx][1]:
                    draw_pacman(window, 3, x, y)
                    x += speed

        elif event.type == pygame.QUIT:
            running = False

        pygame.display.update()

    return x, y, running
