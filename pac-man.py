import pygame
from sys import argv
from configuration import Configuration
from menu import create_menu, pause_game
from game import movement, create_maze, draw_pacgums, move
from assets import BACKGROUNDS, GAME_IMAGES
from time import sleep


def run_game(keys: dict[str, int]) -> None:

    pygame.init()
    window = pygame.display.set_mode((1920, 1080), pygame.RESIZABLE)
    pygame.display.set_caption("Pacman")

    running = True
    state = "main"
    idx = 0
    speed = 3
    maze, maze_obj = create_maze()
    start_time = 0.0
    total_paused_time = 0
    points: dict[str, int] = dict()
    pause_start = 0.0
    converted = False

    while running:
        if state == "pause":
            state, running, idx, paused_time = pause_game(window,
                                                          running, idx, points,
                                                          pause_start)
            total_paused_time += paused_time
        elif state == "collision":
            death_time = pygame.time.get_ticks()
            x, y = (points["width"] // 2) - 48, (points["height"] // 2) - 48
            y = y - y % 48

            while converted:

                if pygame.time.get_ticks() - death_time > 2000:

                    state = "game"
                    converted = False

        elif state != "game":
            game_over_time = pygame.time.get_ticks()

            while converted:
                if pygame.time.get_ticks() - game_over_time > 2000:
                    converted = False

            running, state, idx, start_time, points = create_menu(window,
                                                                  state, idx,
                                                                  points)
            x, y = (points["width"] // 2) - 48, (points["height"] // 2) - 48
            y = y - y % 48

            pacgums = draw_pacgums(maze, points)
            total_paused_time = 0

        if state == "game":
            window.blit(BACKGROUNDS['21'], (0, 0))
            x, y, running, state, pause_start, dircition, converted = movement(window,
                                                         maze, x, y, pacgums,
                                                         keys, start_time,
                                                         points,
                                                        total_paused_time,
                                                        maze_obj, speed, converted)
            if dircition is not None:
                x, y = move(x, y, speed)
        pygame.display.update()

    pygame.quit()


def main() -> None:

    if len(argv) != 2 or (len(argv) == 2 and argv[1] != "config.json"):
        print("Usage: $> python3 pac-man.py config.json")
        return

    Configuration.load_config()
    run_game(Configuration.specs)


if __name__ == '__main__':
    main()
