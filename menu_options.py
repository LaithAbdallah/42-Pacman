import pygame


def menu_options(window: pygame.Surface, running) -> tuple[str, bool]:

    state = "pause"

    for event in pygame.event.get():

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                state = "game"
                return state, running

        elif event.type == pygame.QUIT:
            running = False

    return state, running
