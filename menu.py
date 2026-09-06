import pygame
from assets import MENU_IMAGES, GAME_IMAGES
from commentjson import load, JSONLibraryException
from game import display_maze

y = 136
x = 424

def create_menu(window: pygame.Surface, state: str,
                selected_idx: int, maze) -> tuple[bool, str, int]:

    running = True

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if state == "main":

                if event.key in (pygame.K_TAB, pygame.K_DOWN, pygame.K_s):
                    selected_idx = (selected_idx + 1) % 5
                elif event.key in (pygame.K_UP, pygame.K_w):
                    selected_idx = (selected_idx - 1) % 5

                if event.key in (pygame.K_SPACE, pygame.K_RETURN):

                    if selected_idx == 0:
                        state = "game"
                        return running, state, selected_idx
                    elif selected_idx == 1:
                        state = "controls"
                    elif selected_idx == 2:
                        pass
                    elif selected_idx == 3:
                        pass
                    elif selected_idx == 4:
                        running = False

            elif state == "controls":
                if event.key in (pygame.K_SPACE, pygame.K_RETURN):
                    state = "main"

            # elif state == "game":
            #     global x, y
            #     window.blit(GAME_IMAGES["background"])
            #     window.blit(GAME_IMAGES["pacman"], (x, y))
            #     pos = display_maze(window, maze)

            #     if event.key in (pygame.K_UP, pygame.K_w):
            #         if (y - 8) % 32 == 0:
            #             try:
            #                 if pos[(x, y - 8)]:
            #                     y -= 8
            #             except KeyError:
            #                 pass

            #         else:
            #             y -= 8

            #         window.blit(GAME_IMAGES["pacman"], (x, y))


            #     if event.key in (pygame.K_DOWN, pygame.K_s):
            #         if (y + 8) % 32 == 0:
            #             if pos[(x, y + 8)]:
            #                 y += 8
            #                 window.blit(GAME_IMAGES["pacman"], (x, y))
            #     else:
            #         y += 8


 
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

        window.blit(MENU_IMAGES['scoreboard_img'], (1450, 230))
        window.blit(MENU_IMAGES['border_img'], (1450, 310))

        display_highscores(window)

    if state == "controls":
        window.blit(MENU_IMAGES['controls_window'], (540, 340))

    return running, state, selected_idx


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
    x, y = (1475, 300)

    for key, value in highscores.items():

        if order < 11:

            text = font.render(f"{order}. {key}:    {value}",
                               True, (128, 128, 128))
            y += 40
            order += 1
            window.blit(text, (x, y))
