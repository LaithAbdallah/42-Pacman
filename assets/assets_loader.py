import pygame

background = pygame.image.load('assets/menu/background.png')
controls_window = pygame.image.load('assets/menu/controls_menu.png')

start_img = pygame.image.load('assets/menu/start.png')
selected_start_img = pygame.image.load('assets/menu/start2.png')

controls_img = pygame.image.load('assets/menu/controls.png')
selected_controls_img = pygame.image.load('assets/menu/controls2.png')

cheat_img = pygame.image.load('assets/menu/cheat.png')
selected_cheat_img = pygame.image.load('assets/menu/cheat2.png')

settings_img = pygame.image.load('assets/menu/settings.png')
selected_settings_img = pygame.image.load('assets/menu/settings2.png')

quit_img = pygame.image.load('assets/menu/quit.png')
selected_quit_img = pygame.image.load('assets/menu/quit2.png')

scoreboard_img = pygame.image.load('assets/menu/scoreboard.png')
border_img = pygame.image.load('assets/menu/border.png')

MENU_IMAGES = {
    'background': background, 'controls_window': controls_window,
    'start_img': start_img, 'selected_start_img': selected_start_img,
    'controls_img': controls_img,
    'selected_controls_img': selected_controls_img, 'cheat_img': cheat_img,
    'selected_cheat_img': selected_cheat_img, 'settings_img': settings_img,
    'selected_settings_img': selected_settings_img, 'quit_img': quit_img,
    'selected_quit_img': selected_quit_img, 'scoreboard_img': scoreboard_img,
    'border_img': border_img
}
