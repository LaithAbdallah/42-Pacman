import pygame
from sys import argv
from configuration import Configuration
from menu import create_menu, pause_game
from game import movement, create_maze, draw_pacgums, move, get_score
from assets import BACKGROUNDS, GAME_IMAGES
from time import time
from ghost import Ghost, GhostType
from name_parser import Name, input_name


def run_game(keys: dict[str, int], state) -> None:

    pygame.init()
    window = pygame.display.set_mode((1920, 1080), pygame.RESIZABLE)
    pygame.display.set_caption("Pacman")

    running = True
    state = "main"
    idx = 0
    speed = 3
    maze, maze_obj = create_maze(42)
    start_time = 0.0
    total_paused_time = 0
    points: dict[str, int] = dict()
    pause_start = 0.0
    converted = False
    lives = keys["lives"]
    game_end = False
    level = 1
    Ghost.maze_object = maze_obj
    Ghost.ghost_speed = 8
    ghosts = []

    while running:
        score = get_score()
        if state == "pause":
            state, running, idx, paused_time = pause_game(window,
                                                          running, idx, points,
                                                          pause_start)
            total_paused_time += paused_time
        elif state == "collision":
            death_time = pygame.time.get_ticks()

            x, y = (points["width"] // 2) - 48, (points["height"] // 2) - 48
            y = y - y % 48

            if not keys["lives"]:

                player = Name(player_name="firsttime")
                state = "input"
                keys["lives"] = lives
                converted = False
                game_end = True
                win_loss = "Loss"

            while converted:

                if pygame.time.get_ticks() - death_time > 2000:

                    state = "game"
                    converted = False

        elif state == "next level":

            if level < 10:
                maze, maze_obj = create_maze(0)
                level += 1
                score = get_score()
                state = "game"
                x, y = (points["width"] // 2 - 48,
                        points["height"] // 2 - 48)
                y = y - y % 48
                pacgums = draw_pacgums(maze, points)
                total_paused_time = 0
                start_time = time()
                converted = False
                Ghost.maze_object = maze_obj
            else:
                state = "input"
                win_loss = "Win"
        if state == "input":

            game_end_time = pygame.time.get_ticks()
            game_end = True

            while game_end:

                if pygame.time.get_ticks() - game_end_time > 2000:
                    game_end = False

            running = False

        elif state != "game" and state != "pause":
            game_over_time = pygame.time.get_ticks()

            while game_end:

                if pygame.time.get_ticks() - game_over_time > 2000:
                    game_end = False

            running, state, idx, start_time, points = create_menu(window,
                                                                  state, idx,
                                                                  points)
            # Put them here so points is initialized
            Ghost.maze_points = points
            ghosts = [Ghost(GhostType.INKY, False,),
                      Ghost(GhostType.CLYDE, False),
                      Ghost(GhostType.BLINKY, False),
                      Ghost(GhostType.PINKY, False)]

            x, y = (points["width"] // 2) - 48, (points["height"] // 2) - 48
            y = y - y % 48
            pacgums = draw_pacgums(maze, points)
            total_paused_time = 0
            score = 0
            keys['lives'] = lives
            level = 1
            converted = False
        if state == "game":
            window.blit(BACKGROUNDS['21'], (0, 0))
            x, y, running, state, pause_start,\
            direction, converted = movement(window, maze, x, y, pacgums, keys,
                                 start_time, points, total_paused_time,
                                 converted, score, level, ghosts)

            if direction is not None:
                x, y = move(x, y, speed)
                
    if state == 'input':

        if(input_name(window, points, win_loss)):
            state = "main"
            run_game(keys, state)
            
        
    pygame.quit()


def main() -> None:

    if len(argv) != 2 or (len(argv) == 2 and argv[1] != "config.json"):
        print("Usage: $> python3 pac-man.py config.json")
        return

    Configuration.load_config()
    run_game(Configuration.specs, "main")


if __name__ == '__main__':
    main()
