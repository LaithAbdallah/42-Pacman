import pygame
from mazegenerator import MazeGenerator
from assets import GAME_IMAGES
from enum import Enum
from random import randint
from typing import Any

MOVE_GHOST = pygame.USEREVENT + 1


class GhostType(Enum):

    INKY = (1, 0)
    CLYDE = (26, 0)
    BLINKY = (1, 13)
    PINKY = (26, 13)


class Ghost:

    maze_points: dict[str, int] = dict()
    maze_object: MazeGenerator
    ghost_speed: int = 8

    def __init__(self, type: GhostType, dead: bool) -> None:

        self.type: GhostType = type
        self.name: str = self.type.name.lower()
        self.position: tuple[int, int] = self.type.value
        self.path: str = ''
        self.path_index: int = 0
        self.path_time: float = 0.0
        self.step_count: int = 0
        self.death_time: float
        self.is_dead: bool = False
        self.direction: str = "down"
        self.convert_position()
        if not dead:
            self.death_time = 0.0

    def reset(self, type: GhostType, dead: bool) -> None:

        self.position = self.type.value
        self.path = ''
        self.path_index = 0
        self.path_time = 0.0
        self.step_count = 0
        self.is_dead = False
        self.direction = "down"
        self.convert_position()
        if not dead:
            self.death_time = 0.0

    # Converts ghost's position (column, row) -> (x, y)
    def convert_position(self) -> None:

        column, row = self.position[0], self.position[1]

        x = ((Ghost.maze_points['width'] - (28 * 48)) // 2) + column * 48
        y = ((Ghost.maze_points['height'] - (14 * 48)) // 2) + row * 48

        y -= y % 48  # So y becomes divisble by 48.

        self.position = (x, y)

    def walk_a_step(self, window: pygame.Surface,
                    step: str, is_super: bool) -> tuple[int, int]:

        speed = type(self).ghost_speed
        directions = {
            'N': 'up', 'E': 'right', 'S': 'down', 'W': 'left'
        }
        x, y = self.position

        if step == 'N':
            y -= speed
        elif step == 'E':
            x += speed
        elif step == 'S':
            y += speed
        elif step == 'W':
            x -= speed
        self.direction = directions[step]
        ghost_img = f"{self.name}_{self.direction}"
        if is_super:
            ghost_img = "scared"
        window.blit(GAME_IMAGES[f'{ghost_img}'], (x, y))
        return (x, y)

    def set_path(self, point: tuple[int, int],
                 is_super: bool, width: int, height: int) -> None:

        # Convert points from (x, y) in pixels to maze indices(column, row)
        entry = self.get_indices(self.position, width, height)
        exit = self.get_indices(point, width, height)
        maze_obj = self.__class__.maze_object

        maze_obj._entryx, maze_obj._entryy = entry[0], entry[1]

        # If super is activated, get a random point far away from pacman
        # otherwise just follow him
        if is_super:
            maze_obj._exitx, maze_obj._exity = self.get_scared_point(exit)
        else:
            maze_obj._exitx, maze_obj._exity = exit[0], exit[1]

        maze_obj._find_short_path()
        self.path = maze_obj.shortest_path
        self.path_index = 0  # Reset next path iteration

    def get_scared_point(self,
                         pacman_point: tuple[int, int]) -> tuple[int, int]:

        # Had to hardcode this :3
        is_42 = [(10, 4), (10, 5), (10, 6), (11, 6), (12, 6), (12, 7),
                 (12, 8), (15, 8), (16, 8), (14, 6), (15, 6), (16, 6),
                 (14, 7), (14, 8), (16, 4), (16, 5), (14, 4), (15, 4)]

        x = randint(0, 27)
        y = randint(0, 13)

        # Gets a point thats at least 5 rows/columns far from pacman
        # can't be a 42 cell and can't be the same ghost point
        while (x in range(pacman_point[0] - 5, pacman_point[0] + 5) or
               y in range(pacman_point[1] - 5, pacman_point[1] + 5) or
               (x, y) in is_42 or (x, y) == self.position):

            x = randint(0, 27)
            y = randint(0, 13)

        return x, y

    # Checks whether a collision happened between a ghost & pacman or not
    def check_collision(self, pacman_point: tuple[int, int], width: int,
                        height: int) -> Any:

        point_1 = Ghost.get_indices(self.position, width, height)
        point_2 = Ghost.get_indices(pacman_point, width, height)

        return point_1 == point_2

    @staticmethod
    def get_indices(point: tuple[int, int], width: int,
                    height: int) -> tuple[int, int]:

        row = (point[1] - height) // 48
        column = (point[0] - width) // 48

        return (column, row)

    def can_respawn(self, milliseconds: int) -> bool:

        if self.death_time:
            if pygame.time.get_ticks() - self.death_time > milliseconds:

                self.death_time = 0.0
                self.is_dead = False
                return True

        return False

    def update_path(self, point: tuple[int, int], milliseconds: int,
                    is_super: bool, width: int, height: int) -> None:

        if not self.step_count:  # Has to be in the middle of the cell
            # A ghost gets a new path if:
            # -enough time passed
            # -game just started
            # -pacman ate a super -> needs to run away
            # -it reached its destination
            if (pygame.time.get_ticks() - self.path_time > milliseconds
               or not self.path_time or is_super
               or len(self.path) == self.path_index):

                self.set_path(point, is_super, width, height)
                self.path_time = pygame.time.get_ticks()

    def follow_path(self, window: pygame.Surface, is_super: bool) -> None:

        if not self.death_time:
            if self.path_index < len(self.path):

                step = self.path[self.path_index]
                self.position = self.walk_a_step(window, step, is_super)
                self.step_count += 1

                if self.step_count == 6:
                    self.path_index += 1
                    self.step_count = 0

    def eat_ghost(self) -> None:

        self.death_time = pygame.time.get_ticks()
        self.reset(self.type, True)
        self.is_dead = True
