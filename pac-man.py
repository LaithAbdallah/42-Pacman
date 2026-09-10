import pygame
from sys import argv
from configuration import Configuration
from menu import create_menu
from game import movement, create_maze, draw_pacgums
from menu_options import menu_options
from assets import BACKGROUNDS


def run_game(keys: dict[str, int]) -> None:

    pygame.init()
    window = pygame.display.set_mode((1920, 1080))
    pygame.display.set_caption("Pacman")

    running = True
    state = "main"
    idx = 0
    maze = create_maze()
    pacgums = draw_pacgums(maze)
    x, y = 912, 492
    start_time = 0

    while running:
        if state == "menu_opstions":
            window.blit(BACKGROUNDS['21'], (0, 0))
            state, running = menu_options(window, running)

        elif state != "game":
            running, state, idx, start_time = create_menu(window, state, idx)
        if state == "game":

            window.blit(BACKGROUNDS['21'], (0, 0))
            x, y, running, state = movement(window, maze, x, y,
                                     pacgums, keys, start_time)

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
