import pygame
from mazegenerator import MazeGenerator
from assets import GAME_IMAGES
from typing import Any
from time import time
from ghost import Ghost, GhostType, MOVE_GHOST
from random import randint


pacman_idx = 3
score = 0
idx = 0
direction = None
super_start_time = 0.0
invincible = False


def get_coordinates(indx: tuple[int, int],
                    points: dict[str, int]) -> tuple[int, int]:

    column, row = indx

    x = ((points['width'] - (28 * 48)) // 2) + column * 48
    y = ((points['height'] - (14 * 48)) // 2) + row * 48

    y -= y % 48  # So y becomes divisble by 48.

    return (x, y)


def cheat_mode(window: pygame.Surface,
               points: dict[str, int]) -> dict[tuple[int, int],
                                               tuple[int, int]]:

    gate_points = {(0, 6): get_coordinates((27, 6), points),
                   (27, 6): get_coordinates((0, 6), points),
                   (13, 0): get_coordinates((13, 13), points),
                   (13, 13): get_coordinates((13, 0), points)
                   }
    window.blit(GAME_IMAGES["gate"], (get_coordinates((0, 6), points)))
    window.blit(GAME_IMAGES["gate"], (get_coordinates((27, 6), points)))
    window.blit(GAME_IMAGES["gate"], (get_coordinates((13, 13), points)))
    window.blit(GAME_IMAGES["gate"], (get_coordinates((13, 0), points)))

    return gate_points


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
                    (x, y) not in ghosts) and randint(0, 1):

                pacgums[(x, y)] = 1
                total_pacgums += 1

            else:
                pacgums[(x, y)] = 0
            x += 48

    pacgums['total_pacgums'] = total_pacgums + 4
    # pacgums['total_pacgums'] -= 350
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
        pacgums['total_pacgums'] -= 1

    elif (x, y) in pacgums['super']:
        score += keys['points_per_super_pacgum']
        pacgums['super'].remove((x, y))
        super_start_time = pygame.time.get_ticks()
        pacgums['total_pacgums'] -= 1

    return pacgums


def draw_pacman(window: pygame.Surface, idx: int, x: int, y: int) -> None:

    pacman = ["pacman_up", "pacman_down", "pacman_left", "pacman_right"]
    window.blit(GAME_IMAGES[pacman[idx]], (x, y))


def move(x: int, y: int, speed: int) -> tuple[int, int]:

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
              available: list[list[int]]) -> None | int:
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


def get_score() -> int:
    return score


def movement(window: pygame.Surface, maze: list[list[int]],
             x: int, y: int, pacgums: dict[Any, Any],
             config: dict[str, int], start_time: float,
             points: dict[str, int], paused_time: int,
             converted: bool, game_score: int,
             level: int, ghosts: list[Ghost], cheat: bool) -> (
        tuple[int, int, bool, str, float, int | None, bool]):

    global idx
    global direction
    global pacman_idx
    global score
    global invincible

    score = game_score
    running = True
    state = "game"
    is_super = False

    height = ((points["height"] - (14 * 48)) // 2)
    width = ((points["width"] - (28 * 48)) // 2)

    if state == "game":
        if x % 48 == 0 and y % 48 == 0:
            pacgums = consume_pacgum(config, pacgums, x, y)

        if (pygame.time.get_ticks() - super_start_time > 7000
                or not super_start_time):
            is_super = False
        else:
            is_super = True

        for ghost in ghosts:

            if ghost.can_respawn(5000):
                ghost_img = ghost.name
                if is_super:
                    ghost_img = "scared"
                window.blit(GAME_IMAGES[f'{ghost_img}_down'], ghost.position)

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

        if cheat:
            text = 'ON' if invincible else 'OFF'
            invincibility_text = (
                font.render(f'-K to toggle invincibility invincibility:{text}',
                            True, (135, 165, 185)))
            skip_level_text = font.render('-N to skip level',
                                          True, (135, 165, 185))
            add_heart_text = font.render('-H to add a heart',
                                         True, (135, 165, 185))

            window.blit(invincibility_text, (288, 880))
            window.blit(skip_level_text, (288, 920))
            window.blit(add_heart_text, (700, 920))

        if not converted:

            types = [GhostType.INKY, GhostType.CLYDE, GhostType.BLINKY,
                     GhostType.PINKY]
            for index in range(len(ghosts)):
                ghosts[index].__init__(types[index], False)  # Reset attributes

            converted = True

        display_maze(window, maze, pacgums, pacgums['super'],
                     pacgums['ghosts'], points)
        draw_pacman(window, pacman_idx, x, y)
        if cheat:
            gate_points = cheat_mode(window, points)

        for i in range(len(ghosts)):

            if not ghosts[i].death_time:
                if is_super:
                    ghost_img = "scared"
                else:
                    ghost_img = f"{ghosts[i].name}_{ghosts[i].direction}"
                window.blit(GAME_IMAGES[f'{ghost_img}'],
                            ghosts[i].position)

        available = get_available_cells(maze)

        if x % 48 == 0 and y % 48 == 0:
            row = (y - height) // 48
            column = (x - width) // 48
            idx = row * 28 + column
            direction = auto_move(direction, idx, available)

        if (x / 2) % 24 == 0 and (y / 2) % 24 == 0:

            height -= height % 48

            if cheat:
                gate = Ghost.get_indices((x, y), width, height)
                if gate in gate_points.keys():
                    x, y = gate_points[gate]

            chase_times = {
                'inky': 5000, 'clyde': 4000, 'blinky': 6000, 'pinky': 3000
            }
            for ghost in ghosts:
                ghost.update_path((x, y), chase_times[ghost.name],
                                  is_super, width, height)

            for event in pygame.event.get():

                if event.type == pygame.KEYDOWN:

                    if event.key in (pygame.K_p, pygame.K_ESCAPE):
                        state = "pause"
                        pause_start_time = time()

                    # if event.key in (pygame.K_w, pygame.K_UP):
                    #     if y > height:
                    #         if y % 48 == 0:
                    #             if available[idx][0]:
                    #                 direction = 0
                    #                 pacman_idx = 0

                    # if event.key in (pygame.K_a, pygame.K_LEFT):
                    #     if x > width:
                    #         if x % 48 == 0:
                    #             if available[idx][3]:
                    #                 direction = 3
                    #                 pacman_idx = 2

                    # if event.key in (pygame.K_s, pygame.K_DOWN):
                    #     if y < points["height"] - height - 48:
                    #         if y % 48 == 0:
                    #             if available[idx][2]:
                    #                 direction = 2
                    #                 pacman_idx = 1

                    # if event.key in (pygame.K_d, pygame.K_RIGHT):
                    #     if x < points["width"] - width - 48:
                    #         if x % 48 == 0:
                    #             if available[idx][1]:
                    #                 direction = 1
                    #                 pacman_idx = 3

                    if cheat:

                        if event.key == pygame.K_k:
                            invincible = not invincible
                        elif event.key == pygame.K_n:
                            state = "next level"
                        elif event.key == pygame.K_h:
                            config['lives'] += 1

                if event.type == pygame.QUIT:
                    state = "pause"
                    pause_start_time = time()

                pygame.time.set_timer(MOVE_GHOST, 160, 6)
                if event.type == MOVE_GHOST:

                    for ghost in ghosts:
                        ghost.follow_path(window, is_super)

            if not pacgums['total_pacgums']:
                state = "next level"

            if not config['lives']:
                state = "game over"

            keys = pygame.key.get_pressed()

            if keys[pygame.K_w] or keys[pygame.K_UP]:
                if y > height:
                    if y % 48 == 0:
                        if available[idx][0]:
                            direction = 0
                            pacman_idx = 0

            if keys[pygame.K_a] or keys[pygame.K_LEFT]:
                if x > width:
                    if x % 48 == 0:
                        if available[idx][3]:
                            direction = 3
                            pacman_idx = 2

            if keys[pygame.K_s] or keys[pygame.K_DOWN]:
                if y < points["height"] - height - 48:
                    if y % 48 == 0:
                        if available[idx][2]:
                            direction = 2
                            pacman_idx = 1

            if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
                if x < points["width"] - width - 48:
                    if x % 48 == 0:
                        if available[idx][1]:
                            direction = 1
                            pacman_idx = 3

        font = pygame.font.Font(GAME_IMAGES['font'], 50)
        ready_text = font.render(f"   {config["lives"] - 1} lives\
                                 \n\n Be careful !", True, (242, 221, 176))

        for ghost in ghosts:

            collided = ghost.check_collision((x, y), width, height)

            if collided:

                if invincible and cheat and not is_super:
                    continue
                if not is_super and not ghost.is_dead:

                    config['lives'] -= 1
                    state = "collision"
                    window.blit(GAME_IMAGES["blur"], (0, 0))

                    if config['lives']:
                        window.blit(ready_text, (points['width'] // 2 - 300,
                                                 points['height'] // 2 - 100))
                    else:
                        over_text = font.render("Game Over :( ",
                                                True, (242, 221, 176))
                        window.blit(over_text, (points['width'] // 2 - 300,
                                                points['height'] // 2 - 100))
                elif is_super and not ghost.is_dead:
                    score += config['points_per_ghost']
                    ghost.eat_ghost()

    if state == 'next level' and level < 10:

        level_text = font.render(f"Level {level + 1}", True, (242, 221, 176))
        window.blit(GAME_IMAGES["blur"], (0, 0))
        window.blit(level_text, (points['width'] // 2 - 120,
                                 points['height'] // 2 - 100))

    pygame.display.update()
    return x, y, running, state, pause_start_time, direction, converted
