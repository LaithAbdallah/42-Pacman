import pygame
from assets import MENU_IMAGES
from commentjson import load, JSONLibraryException
from time import time
from typing import Any
from game import count_time


def create_menu(window: pygame.Surface, state: str,
                selected_idx: int, points: dict[str, int]) -> (
                    tuple[bool, str, int, float, Any]):

    start_time = 0.0
    running = True
    cheat = False

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.VIDEORESIZE:
            points = {"width": event.w - event.w % 48,
                      "height": event.h - event.h % 48}
            window = pygame.display.set_mode((points["width"],
                                              points['height']))

        if event.type == pygame.KEYDOWN:

            if state == "main":

                if event.key in (pygame.K_TAB, pygame.K_DOWN, pygame.K_s):
                    selected_idx = (selected_idx + 1) % 5
                elif event.key in (pygame.K_UP, pygame.K_w):
                    selected_idx = (selected_idx - 1) % 5

                if event.key in (pygame.K_SPACE, pygame.K_RETURN):

                    if selected_idx == 0:
                        state = "game"
                        start_time = time()
                    elif selected_idx == 1:
                        state = "controls"
                    elif selected_idx == 2:
                        state = "game"
                        start_time = time()
                        cheat = True
                    elif selected_idx == 3:
                        pass
                    elif selected_idx == 4:
                        running = False

            elif state == "controls":
                if event.key in (pygame.K_SPACE, pygame.K_RETURN):
                    state = "main"

    if state != "game":
        window.blit(MENU_IMAGES['background'], (0, 0))

        if selected_idx == 0:
            window.blit(MENU_IMAGES['selected_start_img'], (50, 250))
        else:
            window.blit(MENU_IMAGES['start_img'], (50, 250))

        if selected_idx == 1:
            window.blit(MENU_IMAGES['selected_controls_img'], (50, 370))
        else:
            window.blit(MENU_IMAGES['controls_img'], (50, 370))

        if selected_idx == 2:
            window.blit(MENU_IMAGES['selected_cheat_img'], (50, 490))
        else:
            window.blit(MENU_IMAGES['cheat_img'], (50, 490))

        if selected_idx == 3:
            window.blit(MENU_IMAGES['selected_settings_img'], (50, 610))
        else:
            window.blit(MENU_IMAGES['settings_img'], (50, 610))

        if selected_idx == 4:
            window.blit(MENU_IMAGES['selected_quit_img'], (50, 730))
        else:
            window.blit(MENU_IMAGES['quit_img'], (50, 730))

        window.blit(MENU_IMAGES['scoreboard_img'], (1500, 225))
        window.blit(MENU_IMAGES['border_img'], (1500, 310))

        display_highscores(window)

    if state == "controls":
        window.blit(MENU_IMAGES['controls_window'], (481, 340))
    pygame.display.update()

    return running, state, selected_idx, start_time, points, cheat


def display_highscores(window: pygame.Surface) -> None:

    highscores = dict()
    data = dict()

    try:
        with open('highscores.json', 'r') as file:
            data = load(file)
    except FileNotFoundError:
        print("highscores.json file doesn't exist. Make sure to have one.")
    except JSONLibraryException:
        print("Wrong JSON format in highscores.json. Make sure to fix it.")

    for key, value in data.items():

        if len(key) <= 10:

            valid = True
            for char in key:

                if not char.isspace() and not char.isalnum():
                    valid = False

            if valid:
                highscores[key] = value

    highscores = dict(sorted(highscores.items(),
                             key=lambda item: item[1], reverse=True))

    font = pygame.font.Font(None, 42)
    order = 1
    x, y = (1525, 300)

    for key, value in highscores.items():

        if order < 11:

            text = font.render(f"{order}. {key}:    {value}",
                               True, (128, 128, 128))
            y += 40
            order += 1
            window.blit(text, (x, y))


def pause_game(window: pygame.Surface, running: bool, idx: int,
               points: dict[str, int], start_time: float) -> \
        (tuple[str, bool, int, int]):

    state = 'pause'
    center = (points['width'] // 2 - 400, points['height'] // 2 - 250)
    window.blit(MENU_IMAGES['pause_img'], center)
    paused_time = 0

    for event in pygame.event.get():

        if event.type == pygame.KEYDOWN:

            if event.key in (pygame.K_TAB, pygame.K_DOWN, pygame.K_s):
                idx = (idx + 1) % 2
            elif event.key in (pygame.K_UP, pygame.K_w):
                idx = (idx - 1) % 2

            if event.key in (pygame.K_SPACE, pygame.K_RETURN):

                if idx == 0:
                    state = 'game'
                    paused_time = count_time(start_time, time())
                elif idx == 1:
                    state = 'main'

        elif event.type == pygame.QUIT:
            running = False

    if state == 'pause':

        if idx == 0:
            window.blit(MENU_IMAGES["selected_resume_img"],
                        (center[0] + 100, center[1] + 200))
        else:
            window.blit(MENU_IMAGES["resume_img"],
                        (center[0] + 100, center[1] + 200))

        if idx == 1:
            window.blit(MENU_IMAGES["selected_menu_img"],
                        (center[0] + 100, center[1] + 325))
        else:
            window.blit(MENU_IMAGES["menu_img"],
                        (center[0] + 100, center[1] + 325))

    pygame.display.update()

    return state, running, idx, paused_time
