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

pause_img = pygame.image.load('assets/menu/pause.png')

resume_img = pygame.image.load('assets/menu/resume.png')
selected_resume_img = pygame.image.load('assets/menu/resume2.png')

menu_img = pygame.image.load('assets/menu/menu.png')
selected_menu_img = pygame.image.load('assets/menu/menu2.png')

input_img = pygame.image.load('assets/menu/input.png')

MENU_IMAGES = {
    'background': background, 'controls_window': controls_window,
    'start_img': start_img, 'selected_start_img': selected_start_img,
    'controls_img': controls_img,
    'selected_controls_img': selected_controls_img, 'cheat_img': cheat_img,
    'selected_cheat_img': selected_cheat_img, 'settings_img': settings_img,
    'selected_settings_img': selected_settings_img, 'quit_img': quit_img,
    'selected_quit_img': selected_quit_img, 'scoreboard_img': scoreboard_img,
    'border_img': border_img, 'pause_img': pause_img, 'resume_img': resume_img,
    'selected_resume_img': selected_resume_img, 'menu_img': menu_img,
    'selected_menu_img': selected_menu_img, 'input_img': input_img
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

inky_right = pygame.image.load('assets/game/inky_right.png')
inky_left = pygame.image.load('assets/game/inky_left.png')
inky_up = pygame.image.load('assets/game/inky_up.png')
inky_down = pygame.image.load('assets/game/inky_down.png')

clyde_right = pygame.image.load('assets/game/clyde_right.png')
clyde_left = pygame.image.load('assets/game/clyde_left.png')
clyde_up = pygame.image.load('assets/game/clyde_up.png')
clyde_down = pygame.image.load('assets/game/clyde_down.png')

pinky_right = pygame.image.load('assets/game/pinky_right.png')
pinky_left = pygame.image.load('assets/game/pinky_left.png')
pinky_up = pygame.image.load('assets/game/pinky_up.png')
pinky_down = pygame.image.load('assets/game/pinky_down.png')

blinky_right = pygame.image.load('assets/game/blinky_right.png')
blinky_left = pygame.image.load('assets/game/blinky_left.png')
blinky_up = pygame.image.load('assets/game/blinky_up.png')
blinky_down = pygame.image.load('assets/game/blinky_down.png')
gate = pygame.image.load('assets/game/gate.png')
blur = pygame.image.load("assets/game/blurred.png")
scared = pygame.image.load("assets/game/ghost_scared.png")

heart = pygame.image.load('assets/game/heart.png')

GAME_IMAGES = {
    "0": g_0, "1": g_1, "2": g_2, "3": g_3, "4": g_4, "5": g_5,
    "6": g_6, "7": g_7, "8": g_8, "9": g_9, "10": g_10, "11": g_11,
    "12": g_12, "13": g_13, "14": g_14, "15": g_15,
    "pacman_up": pacman_up, "pacman_down": pacman_down,
    "pacman_left": pacman_left, "pacman_right": pacman_right,
    "coin": coin, 'font': font, 'super': super, 'inky_up': inky_up,
    'inky_left': inky_left, 'inky_right': inky_right, 'inky_down': inky_down,
    'clyde_up': clyde_up, 'clyde_left': clyde_left, 'clyde_right': clyde_right,
    'clyde_down': clyde_down, 'pinky_up': pinky_up, 'pinky_left': pinky_left,
    'pinky_right': pinky_right, 'pinky_down': pinky_down,
    'blinky_up': blinky_up, 'blinky_left': blinky_left,
    'blinky_right': blinky_right, 'blinky_down': blinky_down,
    'heart': heart, "blur": blur, "gate": gate, "scared": scared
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


BACKGROUNDS = {
    '1': bg1, '2': bg2, '3': bg3, '4': bg4, '5': bg5, '6': bg6,
    '7': bg7, '8': bg8, '9': bg9, '10': bg10, '11': bg11, '12': bg12,
    '13': bg13, '14': bg14, '15': bg15, '16': bg16, '17': bg17,
    '18': bg18, '19': bg19, '20': bg20, '21': bg21
}
