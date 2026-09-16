from mazegenerator import MazeGenerator
import pygame
from assets import GAME_IMAGES


next_step = pygame.USEREVENT + 1


def follow_path(step: str, x: int, y: int):

    speed = 48

    if step.upper() == "S":
        y += speed
    elif step.upper() == "N":
        y -= speed
    elif step.upper() == "W":
        x -= speed
    elif step.upper() == "E":
        x += speed

    return x, y


x = 96
y = 48

def move_ghost(maze_obj: MazeGenerator, window: pygame.Surface,
               entry: tuple[int, int], exit: tuple[int, int],
               ghost: str, points: dict[str, int]):

    global x
    global y

    # x = ((points["height"] - (14 * 48)) // 2) + entry[0] * 48
    # y = ((points["width"] - (28 * 48)) // 2) + entry[1] * 48

    maze_obj._entryx = entry[0]
    maze_obj._entryy = entry[1]

    maze_obj._exitx = exit[0]
    maze_obj._exity = exit[1]

    maze_obj._find_short_path()

    path = maze_obj._shortest_path
    window.blit(GAME_IMAGES[ghost], (x, y))
    for step in path:

        pygame.time.set_timer(next_step, 200, 1)
        for event in pygame.event.get():

            if event.type == next_step:
                x, y = follow_path(step, x, y)
        window.blit(GAME_IMAGES[ghost], (x, y))
        pygame.display.update()
