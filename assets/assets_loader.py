import pygame

background = pygame.image.load('menu/background.png')
controls_window = pygame.image.load('menu/controls_menu.png')

start_img =  pygame.image.load('menu/start.png')
selected_start_img = pygame.image.load('menu/start2.png')

controls_img = pygame.image.load('menu/controls.png')
selected_controls_img = pygame.image.load('menu/controls2.png')

cheat_img = pygame.image.load('menu/cheat.png')
selected_cheat_img = pygame.image.load('menu/cheat2.png')

settings_img = pygame.image.load('menu/settings.png')
selected_settings_img = pygame.image.load('menu/settings2.png')

quit_img = pygame.image.load('menu/quit.png')
selected_quit_img = pygame.image.load('menu/quit2.png')

scoreboard_img = pygame.image.load('menu/scoreboard.png')
border_img = pygame.image.load('menu/border.png')

MENU_IMAGES = {
    background, controls_window, start_img, selected_start_img, controls_img,
    selected_controls_img, cheat_img, selected_cheat_img, settings_img,
    selected_settings_img, quit_img, selected_quit_img, scoreboard_img,
    border_img
}