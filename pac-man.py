import pygame
from sys import argv
from configuration import Configuration
from menu import create_menu
from game import movement, create_maze, draw_pacgums
from menu_options import menu_options
from assets import BACKGROUNDS


def run_game(keys: dict[str, int]) -> None:

    pygame.init()
    window = pygame.display.set_mode((1920, 1080), pygame.RESIZABLE)
    pygame.display.set_caption("Pacman")

    running = True
    state = "main"
    idx = 0
    maze = create_maze()

    start_time = 0
    points = {}
    while running:
        if state == "menu_opstions":
            window.blit(BACKGROUNDS['21'], (0, 0))
            state, running = menu_options(window, running)

        elif state != "game":
            running, state, idx, start_time, points = create_menu(window, state, idx, points)
            x, y = (points["width"] // 2) - 48, (points["hight"] // 2) - 48
            pacgums = draw_pacgums(maze, points)
        if state == "game":
            window.blit(BACKGROUNDS['21'], (0, 0))
            x, y, running, state = movement(window, maze, x, y,
                                     pacgums, keys, start_time, points)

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
