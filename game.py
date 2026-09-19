import pygame
from mazegenerator import MazeGenerator
from assets import GAME_IMAGES
from typing import Any, Optional
from time import time, sleep
from ghost import get_path, follow_path, get_coords, get_indices
from random import randint

pacman_idx = 3
score = 0
idx = 0
direction = None
super_start_time = 0.0

path_time = {
    'inky': 0.0, 'clyde': 0.0, 'blinky': 0.0, 'pinky': 0.0
}

ghost_positions = {
    'inky': (1, 0), 'clyde': (26, 0), 'blinky': (1, 13), 'pinky': (26, 13)
}

ghost_indices = {
    'inky': 0, 'clyde': 0, 'blinky': 0, 'pinky': 0
}

ghost_paths = {
    'inky': '', 'clyde': '', 'blinky': '', 'pinky': ''
}

ghost_count = {
    'inky': 0, 'clyde': 0, 'blinky': 0, 'pinky': 0
}

death_time = {
    'inky': 0.0, 'clyde': 0.0, 'blinky': 0.0, 'pinky': 0.0
}

MOVE_GHOST= pygame.USEREVENT + 1


def count_time(first_time: float, second_time: float) -> int:

    return int(second_time - first_time)


def create_maze(seed: int) -> tuple[list[list[int]], MazeGenerator]:

    maze = MazeGenerator((28, 14), False, (0, 0), (-1, -1), seed)
    cells = maze.maze

    return cells, maze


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
                 super_pacgums: list[tuple[int, int]],
                 ghosts: list[tuple[int, int]],
                 points: dict[str, int]) -> None:

    y = ((points["height"] - (14 * 48)) // 2)
    y -= y % 48
    y -= 48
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


def draw_pacgums(maze: list[list[int]],
                 points: dict[str, int]) -> dict[Any, Any]:

    pacgums = dict()
    super_pacgums = get_objects(maze, points)[0]
    ghosts = get_objects(maze, points)[1]

    total_pacgums = 0
    y = ((points["height"] - (14 * 48)) // 2) - 48
    y -= y % 48

    for row in maze:

        y += 48
        x = ((points["width"] - (28 * 48)) // 2)
        for cell in row:

            if (cell != 15 and (x, y) not in super_pacgums and
                    (x, y) not in ghosts):
                pacgums[(x, y)] = 1
                total_pacgums += 1
            else:
                pacgums[(x, y)] = 0
            x += 48

    pacgums['total_pacgums'] = total_pacgums
    pacgums['super'] = super_pacgums
    pacgums['ghosts'] = ghosts
    return pacgums


def get_objects(maze: list[list[int]], points: dict[str, int]) -> (
        tuple[list[tuple[int, int]], list[tuple[int, int]]]):

    super_pacgums = []
    ghosts = []
    y = ((points["height"] - (14 * 48)) // 2) - 48
    y -= y % 48

    for row in range(len(maze)):

        y += 48
        x = ((points["width"] - (28 * 48)) // 2)
        for cell in range(len(maze[row])):

            if (row, cell) in [(0, 0), (0, 27), (13, 0), (13, 27)]:
                super_pacgums.append((x, y))
            elif (row, cell) in [(0, 1), (0, 26), (13, 1), (13, 26)]:
                ghosts.append((x, y))
            x += 48

    return super_pacgums, ghosts


def consume_pacgum(keys: dict[str, int], pacgums: dict[Any, Any],
                   x: int, y: int) -> dict[Any, Any]:

    global score, super_start_time

    if pacgums[(x, y)]:
        score += keys['points_per_pacgum']
        pacgums[(x, y)] = 0

    elif (x, y) in pacgums['super']:
        score += keys['points_per_super_pacgum']
        pacgums['super'].remove((x, y))
        super_start_time = pygame.time.get_ticks()

    return pacgums


def draw_pacman(window: pygame.Surface, idx: int, x: int, y: int) -> None:

    pacman = ["pacman_up", "pacman_down", "pacman_left", "pacman_right"]
    window.blit(GAME_IMAGES[pacman[idx]], (x, y))


def move(x: int, y: int, speed: int) -> tuple[int, int]:

    global direction
    if direction == 0:
        y -= speed
    elif direction == 1:
        x += speed
    elif direction == 2:
        y += speed
    elif direction == 3:
        x -= speed
    return x, y


def auto_move(postion: int, idx: int,
              available: list[list[int]]) -> Optional[None | int]:
    if postion == 0:
        if available[idx][0]:
            postion = 0
        else:
            postion = None

    elif postion == 1:
        if available[idx][1]:
            postion = 1
        else:
            postion = None

    elif postion == 2:

        if available[idx][2]:
            postion = 2
        else:
            postion = None

    elif postion == 3:
        if available[idx][3]:
            postion = 3
        else:
            postion = None

    return postion


def check_collision(point: tuple[int, int], width: int, height: int) -> tuple[bool, str]:

    point = get_indices(point, width, height)
    ghost = ''
    for key, value in ghost_positions.items():

        ghost_point = get_indices(value, width, height)
        if point == ghost_point:
            ghost = key
            return True, ghost

    return False, ghost


def get_score() -> int:
    return score


def scared_points(point: tuple[int, int],
                  pacman_point: tuple[int, int]) -> tuple[int, int]:

    is_42 = [(10, 4), (10, 5), (10, 6), (11, 6), (12, 6), (12, 7), (12, 8),
             (15, 8), (16, 8), (14, 6), (15, 6), (16, 6), (14, 7), (14, 8),
             (16, 4), (16, 5), (14, 4), (15, 4)]
    x = randint(0, 27)
    y = randint(0, 13)

    while (x in range(pacman_point[0] - 5, pacman_point[0] + 5) or
            y in range(pacman_point[1] - 5, pacman_point[1] + 5)) or (x, y) in is_42 or (x, y) == point:

        x = randint(0, 27)
        y = randint(0, 13)

    return x, y


def movement(window: pygame.Surface, maze: list[list[int]],
             x: int, y: int, pacgums: dict[Any, Any],
             config: dict[str, int], start_time: float,
             points: dict[str, int], paused_time: int,
             maze_obj: MazeGenerator, speed: int,
             converted: bool, game_score: int,
             level: int) -> (
        tuple[int, int, bool, str, float]):

    global idx
    global direction
    global pacman_idx
    global ghost_positions, ghost_indices, ghost_paths, ghost_count, path_time
    global score

    score = game_score
    running = True
    state = "game"
    is_super = False

    height = ((points["height"] - (14 * 48)) // 2)
    width = ((points["width"] - (28 * 48)) // 2)

    if state == "game":
        if x % 48 == 0 and y % 48 == 0:
            pacgums = consume_pacgum(config, pacgums, x, y)

        if pygame.time.get_ticks() - super_start_time > 7000:
            is_super = False
        else:
            is_super = True

        for ghost in death_time.keys():

            if death_time[ghost]:

                if pygame.time.get_ticks() - death_time[ghost] > 5000:

                    death_time[ghost] = 0.0


        font = pygame.font.Font(GAME_IMAGES['font'], 28)
        score_text = font.render(f'Score:{score}', True, (242, 221, 176))
        window.blit(score_text, (width, height - 52))

        level_text = font.render(f'Level:{level}', True, (255, 140, 66))
        window.blit(level_text, (width + 900, height - 52))

        pause_start_time = 0.0

        current_time = count_time(start_time, time())
        remaining = config['level_max_time'] - current_time + paused_time
        if remaining == 0:
            running = False
            return x, y, running, state, pause_start_time, direction, converted

        time_text = font.render(f'Time\n {remaining}', True,
                                (38, 26, 18))
        window.blit(time_text, (905, 32))

        font = pygame.font.Font(GAME_IMAGES['font'], 20)
        lives_left = font.render(f'x{config['lives']}', True, (242, 221, 176))
        window.blit(GAME_IMAGES['heart'], (width + 1240, height - 70))
        window.blit(lives_left, (width + 1290, height - 52))

        if not converted:

            ghost_indices['inky'] = 0
            ghost_indices['clyde'] = 0
            ghost_indices['blinky'] = 0
            ghost_indices['pinky'] = 0

            ghost_paths['inky'] = ''
            ghost_paths['clyde'] = ''
            ghost_paths['blinky'] = ''
            ghost_paths['pinky'] = ''

            ghost_count['inky'] = 0
            ghost_count['clyde'] = 0
            ghost_count['blinky'] = 0
            ghost_count['pinky'] = 0

            ghost_positions['inky'] = get_coords(points, 0, 1)
            ghost_positions['clyde'] = get_coords(points, 0, 26)
            ghost_positions['blinky'] = get_coords(points, 13, 1)
            ghost_positions['pinky'] = get_coords(points, 13, 26)
            # path_time = pygame.time.get_ticks()
            converted = True

        display_maze(window, maze, pacgums, pacgums['super'],
                     pacgums['ghosts'], points)
        draw_pacman(window, pacman_idx, x, y)
        for ghost in ['inky', 'clyde', 'blinky', 'pinky']:

            if not death_time[ghost]:
                window.blit(GAME_IMAGES[f'{ghost}_down'], ghost_positions[ghost])

        available = get_available_cells(maze)

        if x % 48 == 0 and y % 48 == 0:
            row = (y - height) // 48
            column = (x - width) // 48
            idx = row * 28 + column
            direction = auto_move(direction, idx, available)

        if (x / 2) % 24 == 0 and (y / 2) % 24 == 0:

            height -= height % 48
            if (pygame.time.get_ticks() - path_time['inky'] > 5000 or not path_time['inky'] or is_super or len(ghost_paths['inky']) == ghost_indices['inky']) and not ghost_count['inky']:
                ghost_paths['inky'], ghost_indices['inky'] = get_path(maze_obj, ghost_positions['inky'], (x, y), width, height, is_super)
                path_time['inky'] = pygame.time.get_ticks()
            if (pygame.time.get_ticks() - path_time['clyde'] > 4000 or not path_time['clyde'] or is_super or len(ghost_paths['clyde']) == ghost_indices['clyde']) and not ghost_count['clyde']:
                ghost_paths['clyde'], ghost_indices['clyde'] = get_path(maze_obj, ghost_positions['clyde'], (x, y), width, height, is_super)
                path_time['clyde'] = pygame.time.get_ticks()
            if (pygame.time.get_ticks() - path_time['blinky'] > 6000 or not path_time['blinky'] or is_super or len(ghost_paths['blinky']) == ghost_indices['blinky']) and not ghost_count['blinky']:
                ghost_paths['blinky'], ghost_indices['blinky'] = get_path(maze_obj, ghost_positions['blinky'], (x, y), width, height, is_super)
                path_time['blinky'] = pygame.time.get_ticks()

            if (pygame.time.get_ticks() - path_time['pinky'] > 3000 or not path_time['pinky'] or is_super or len(ghost_paths['pinky']) == ghost_indices['pinky']) and not ghost_count['pinky']:
                ghost_paths['pinky'], ghost_indices['pinky'] = get_path(maze_obj, ghost_positions['pinky'], (x, y), width, height, is_super)
                path_time['pinky'] = pygame.time.get_ticks()
            for event in pygame.event.get():

                if event.type == pygame.KEYDOWN:

                    if event.key in (pygame.K_p, pygame.K_ESCAPE):
                        state = "pause"
                        pause_start_time = time()

                if event.type == pygame.QUIT:
                    state = "pause"
                    pause_start_time = time()

                pygame.time.set_timer(MOVE_GHOST, 160, 6)
                if event.type == MOVE_GHOST:

                    if not death_time['inky']:
                        if ghost_indices['inky'] < len(ghost_paths['inky']):
                            step = ghost_paths['inky'][ghost_indices['inky']]
                            ghost_positions['inky'] = follow_path(window, 'inky', step, speed, ghost_positions['inky'][0], ghost_positions['inky'][1])
                            ghost_count['inky'] += 1

                            if ghost_count['inky'] == 6:

                                ghost_indices['inky'] += 1
                                ghost_count['inky'] = 0

                    if not death_time['clyde']:
                        if ghost_indices['clyde'] < len(ghost_paths['clyde']):
                            step = ghost_paths['clyde'][ghost_indices['clyde']]
                            ghost_positions['clyde'] = follow_path(window, 'clyde', step, speed, ghost_positions['clyde'][0], ghost_positions['clyde'][1])
                            ghost_count['clyde'] += 1

                            if ghost_count['clyde'] == 6:
                                ghost_indices['clyde'] += 1
                                ghost_count['clyde'] = 0

                    if not death_time['blinky']:
                        if ghost_indices['blinky'] < len(ghost_paths['blinky']):
                            step = ghost_paths['blinky'][ghost_indices['blinky']]
                            ghost_positions['blinky'] = follow_path(window, 'blinky', step, speed, ghost_positions['blinky'][0], ghost_positions['blinky'][1])
                            ghost_count['blinky'] += 1

                            if ghost_count['blinky'] == 6:
                                ghost_indices['blinky'] += 1
                                ghost_count['blinky'] = 0

                    if not death_time['pinky']:
                        if ghost_indices['pinky'] < len(ghost_paths['pinky']):
                            step = ghost_paths['pinky'][ghost_indices['pinky']]
                            ghost_positions['pinky'] = follow_path(window, 'pinky', step, speed, ghost_positions['pinky'][0], ghost_positions['pinky'][1])
                            ghost_count['pinky'] += 1

                            if ghost_count['pinky'] == 6:
                                ghost_indices['pinky'] += 1
                                ghost_count['pinky'] = 0

            if score == (pacgums['total_pacgums'] * config['points_per_pacgum'] +
                         4 * config['points_per_super_pacgum']):
                state = "next level"
                level += 1
            if not config['lives']:
                state = "game over"

            keys = pygame.key.get_pressed()

            if keys[pygame.K_w] or keys[pygame.K_UP]:
                if y > height:
                    if y % 48 == 0:
                        if available[idx][0]:
                            direction = 0
                            pacman_idx = 0

            elif keys[pygame.K_a] or keys[pygame.K_LEFT]:
                if x > width:
                    if x % 48 == 0:
                        if available[idx][3]:
                            direction = 3
                            pacman_idx = 2

            elif keys[pygame.K_s] or keys[pygame.K_DOWN]:
                if y < points["height"] - height - 48:
                    if y % 48 == 0:
                        if available[idx][2]:
                            direction = 2
                            pacman_idx = 1

            elif keys[pygame.K_d] or keys[pygame.K_RIGHT]:
                if x < points["width"] - width - 48:
                    if x % 48 == 0:
                        if available[idx][1]:
                            direction = 1
                            pacman_idx = 3

    font = pygame.font.Font(GAME_IMAGES['font'], 50)
    ready_text = font.render(f"   {config["lives"]} lives\n\n Be careful !", True, (242, 221, 176))
    collided, ghost = check_collision((x, y), width, height)

    if collided:

        if not is_super:

            config['lives'] -= 1
            state = "collision"
            window.blit(GAME_IMAGES["blur"], (0, 0))

            if config['lives']:
                window.blit(ready_text, (points['width'] // 2 - 300, points['height'] // 2 - 100))
            else:
                over_text = font.render("Game Over :( ", True, (242, 221, 176))
                window.blit(over_text, (points['width'] // 2 - 300, points['height'] // 2 - 100))

        else:

            score += config['points_per_ghost']
            death_time[ghost] = pygame.time.get_ticks()
            positions = {
                'inky': (1, 0), 'clyde': (26, 0), 'blinky': (1, 13), 'pinky': (26, 13)
            }
            path_time[ghost] = 0.0
            ghost_positions[ghost] = get_coords(points, positions[ghost][1], positions[ghost][0])
            ghost_indices[ghost] = 0
            ghost_paths[ghost] = get_path(maze_obj, positions[ghost], (x, y), width, height, is_super)
            ghost_count[ghost] = 0


    elif state == 'next level':

        level_text = font.render(f"Level {level}", True, (242, 221, 176))
        window.blit(GAME_IMAGES["blur"], (0, 0))
        window.blit(level_text, (points['width'] // 2 - 100, points['height'] // 2 - 100))

    pygame.display.update()
    return x, y, running, state, pause_start_time, direction, converted
