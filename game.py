import pygame
from mazegenerator import MazeGenerator
from assets import GAME_IMAGES
from typing import Any
from time import time

pacman_idx = 3
score = 0


def count_time(first_time, second_time) -> int:

    return int(second_time - first_time)


def create_maze() -> list[list[int]]:

    maze = MazeGenerator((28, 14), False, (0, 0), (-1, -1), 0)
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


def display_maze(window: pygame.Surface, maze: list[list[int]],
                 coins: dict[tuple[int, int], int],
                 super_pacgums: list[tuple[int, int]], points) -> None:

    y = ((points["height"] - (14 * 48)) // 2) - 48
    for row in maze:
        y += 48
        x = ((points["width"] - (28 * 48)) // 2)
        for cell in row:
            window.blit(GAME_IMAGES[f'{cell}'], (x, y))
            if coins[(x, y)]:
                window.blit(GAME_IMAGES['coin'], (x, y))
            elif (x, y) in super_pacgums:
                window.blit(GAME_IMAGES['super'], (x, y))
            x += 48


def draw_pacgums(maze: list[list[int]], points) -> dict[Any, Any]:

    pacgums = dict()
    super_pacgums = draw_super(maze, points)
    total_pacgums = 0
    y = ((points["height"] - (14 * 48)) // 2) - 48

    for row in maze:

        y += 48
        x = ((points["width"] - (28 * 48)) // 2)
        for cell in row:

            if cell != 15 and (x, y) not in super_pacgums:
                pacgums[(x, y)] = 1
                total_pacgums += 1
            else:
                pacgums[(x, y)] = 0
            x += 48

    pacgums['total_pacgums'] = total_pacgums
    pacgums['super'] = super_pacgums
    return pacgums


def draw_super(maze: list[list[int]], points) -> list[tuple[int, int]]:

    super_pacgums = []
    y = ((points["height"] - (14 * 48)) // 2) - 48

    for row in range(len(maze)):

        y += 48
        x = ((points["width"] - (28 * 48)) // 2)
        for cell in range(len(maze[row])):

            if (row, cell) in [(0, 0), (0, 27), (13, 0), (13, 27)]:
                super_pacgums.append((x, y))
            x += 48

    return super_pacgums


def consume_pacgum(keys: dict[str, int], pacgums: dict[Any, Any],
                   x: int, y: int) -> dict[Any, Any]:

    global score
    if pacgums[(x, y)]:
        score += keys['points_per_pacgum']
        pacgums[(x, y)] = 0

    elif (x, y) in pacgums['super']:
        score += keys['points_per_super_pacgum']
        pacgums['super'].remove((x, y))

    return pacgums


def draw_pacman(window: pygame.Surface, idx: int, x: int, y: int) -> None:

    pacman = ["pacman_up", "pacman_down", "pacman_left", "pacman_right"]
    window.blit(GAME_IMAGES[pacman[idx]], (x, y))


def movement(window: pygame.Surface, maze: list[list[int]],
             x: int, y: int, pacgums: dict[Any, Any],
             keys: dict[str, int], start_time: float, points: Any) -> tuple[int, int, bool, str]:

    global score
    global pacman_idx
    speed = 48
    running = True
    state = "game"

    height = ((points["height"] - (14 * 48)) // 2)
    width = ((points["width"] - (28 * 48)) // 2)

    if state == "game":
        pacgums = consume_pacgum(keys, pacgums, x, y)

        font = pygame.font.Font(GAME_IMAGES['font'], 28)
        score_text = font.render(f'Score:{score}', True, (242, 221, 176))
        window.blit(score_text, (width, height - 28))

        current_time = count_time(start_time, time())
        max_time = keys['level_max_time']
        if max_time - current_time == 0:
            running = False
            return x, y, running, state
        time_text = font.render(f'Time\n {max_time - current_time}', True,
                                (38, 26, 18))
        window.blit(time_text, (905, 32))

        display_maze(window, maze, pacgums, pacgums['super'], points)
        draw_pacman(window, pacman_idx, x, y)

        available = get_available_cells(maze)
        row = (y - height) // 48
        column = (x - width) // 48
        idx = row * 28 + column

        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:

                if event.key in (pygame.K_UP, pygame.K_w) and y > height:

                    if available[idx][0]:
                        pacman_idx = 0
                        y -= speed

                elif event.key in (pygame.K_DOWN, pygame.K_s) and y < (points["height"] - height) - speed:

                    if available[idx][2]:
                        pacman_idx = 1
                        y += speed

                elif event.key in (pygame.K_LEFT, pygame.K_a) and x > width:

                    if available[idx][3]:
                        pacman_idx = 2
                        x -= speed

                elif event.key in (pygame.K_RIGHT,
                                   pygame.K_d) and x < (points["width"] - width) - speed:

                    if available[idx][1]:
                        pacman_idx = 3
                        x += speed

                elif event.key in (pygame.K_p, pygame.K_ESCAPE):
                    state = "pause"

            elif event.type == pygame.QUIT:
                state = "pause"

            if score == (pacgums['total_pacgums'] * keys['points_per_pacgum'] +
                         4 * keys['points_per_super_pacgum']):
                running = False

    pygame.display.update()
    return x, y, running, state
