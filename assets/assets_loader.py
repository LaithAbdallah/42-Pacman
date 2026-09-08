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

g_0 = pygame.image.load("assets/game/0.png")
g_1 = pygame.image.load("assets/game/1.png")
g_2 = pygame.image.load("assets/game/2.png")
g_3 = pygame.image.load("assets/game/3.png")
g_4 = pygame.image.load("assets/game/4.png")
g_5 = pygame.image.load("assets/game/5.png")
g_6 = pygame.image.load("assets/game/6.png")
g_7 = pygame.image.load("assets/game/7.png")
g_8 = pygame.image.load("assets/game/8.png")
g_9 = pygame.image.load("assets/game/9.png")
g_10 = pygame.image.load("assets/game/10.png")
g_11 = pygame.image.load("assets/game/11.png")
g_12 = pygame.image.load("assets/game/12.png")
g_13 = pygame.image.load("assets/game/13.png")
g_14 = pygame.image.load("assets/game/14.png")
g_15 = pygame.image.load("assets/game/15.png")
pacman_up = pygame.image.load("assets/game/camel_up.png")
pacman_down = pygame.image.load("assets/game/camel_down.png")
pacman_left = pygame.image.load("assets/game/camel_left.png")
pacman_right = pygame.image.load("assets/game/camel_right.png")
coin = pygame.image.load('assets/game/coin.png')
font = 'assets/game/PressStart2P-Regular.ttf'
super = pygame.image.load('assets/game/fig.png')

GAME_IMAGES = {
    "0": g_0, "1": g_1, "2": g_2, "3": g_3, "4": g_4, "5": g_5,
    "6": g_6, "7": g_7, "8": g_8, "9": g_9, "10": g_10, "11": g_11,
    "12": g_12, "13": g_13, "14": g_14, "15": g_15,
    "pacman_up": pacman_up, "pacman_down": pacman_down,
    "pacman_left": pacman_left, "pacman_right": pacman_right,
    "coin": coin, 'font': font, 'super': super
}

bg1 = pygame.image.load('assets/background/background1.png')
bg2 = pygame.image.load('assets/background/background2.png')
bg3 = pygame.image.load('assets/background/background3.png')
bg4 = pygame.image.load('assets/background/background4.png')
bg5 = pygame.image.load('assets/background/background5.png')
bg6 = pygame.image.load('assets/background/background6.png')
bg7 = pygame.image.load('assets/background/background7.png')
bg8 = pygame.image.load('assets/background/background8.png')
bg9 = pygame.image.load('assets/background/background9.png')
bg10 = pygame.image.load('assets/background/background10.png')
bg11 = pygame.image.load('assets/background/background11.png')
bg12 = pygame.image.load('assets/background/background12.png')
bg13 = pygame.image.load('assets/background/background13.png')
bg14 = pygame.image.load('assets/background/background14.png')
bg15 = pygame.image.load('assets/background/background15.png')
bg16 = pygame.image.load('assets/background/background16.png')
bg17 = pygame.image.load('assets/background/background17.png')
bg18 = pygame.image.load('assets/background/background18.png')
bg19 = pygame.image.load('assets/background/background19.png')
bg20 = pygame.image.load('assets/background/background20.png')
bg21 = pygame.image.load('assets/background/background21.png')
bg22 = pygame.image.load('assets/background/background22.jpeg')
bg23 = pygame.image.load('assets/background/background23.png')

BACKGROUNDS = {
    '1': bg1, '2': bg2, '3': bg3, '4': bg4, '5': bg5, '6': bg6,
    '7': bg7, '8': bg8, '9': bg9, '10': bg10, '11': bg11, '12': bg12,
    '13': bg13, '14': bg14, '15': bg15, '16': bg16, '17': bg17,
    '18': bg18, '19': bg19, '20': bg20, '21': bg21, '22': bg22,
    '23': bg23
}
