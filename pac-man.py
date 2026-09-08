import pygame
from sys import argv
from configuration import Configuration
from typing import Any
from menu import create_menu
from game import movement, create_maze
from assets import BACKGROUNDS


def run_game(keys: dict[str, Any]) -> None:

    pygame.init()
    window = pygame.display.set_mode((1920, 1080))
    pygame.display.set_caption("Pacman")

    running = True
    state = "main"
    idx = 0
    maze = create_maze()
    x, y = 416, 128

    while running:

        running, state, idx = create_menu(window, state, idx)
        if state == "game":
            window.blit(BACKGROUNDS['11'], (0, 0))  # 7 9 11 12 17
            x , y, running = movement(window, maze, x, y)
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
