import pygame
from mazegenerator import MazeGenerator
from assets import GAME_IMAGES




def follow_path(window: pygame.Surface, ghost: str, step: str, speed: int, x: int, y: int):

    direction = ''
    speed = 8

    if step == "S":
        y += speed
        direction = 'down'
    elif step == "N":
        y -= speed
        direction = 'up'
    elif step == "W":
        x -= speed
        direction = 'left'
    elif step == "E":
        x += speed
        direction = 'right'

    window.blit(GAME_IMAGES[f'{ghost}_{direction}'], (x, y))

    return x, y


def get_path(maze_obj: MazeGenerator, entry: tuple[int, int], exit: tuple[int, int], width: int, height: int, is_super: bool) -> str:

    from game import scared_points
    # Converts each point from (x, y) in pixels to maze indices(column, row)
    entry = get_indices(entry, width, height)
    exit = get_indices(exit, width, height)

    maze_obj._entryx = entry[0]
    maze_obj._entryy = entry[1]

    if is_super:
        maze_obj._exitx, maze_obj._exity = scared_points(entry, exit, maze_obj) 
    else:
        maze_obj._exitx = exit[0]
        maze_obj._exity = exit[1]

    maze_obj._find_short_path()
    path = maze_obj._shortest_path

    return path, 0


def get_coords(points: dict[str, int], row: int, column: int):

    x = ((points["width"] - (28 * 48)) // 2) + column * 48
    y = ((points["height"] - (14 * 48)) // 2) + row * 48
    y -= y % 48


    return (x, y)


def get_indices(point: tuple[int, int], width: int, height: int):

    row = (point[1] - height) // 48
    column = (point[0] - width) // 48

    return (column, row)