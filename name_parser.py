from pydantic import BaseModel, Field, model_validator, ValidationError
import pygame
from assets import MENU_IMAGES, GAME_IMAGES


class Name(BaseModel):

    player_name: str =  Field(min_length=0, max_length=10)

    @model_validator(mode='after')
    def validate_name(self) -> 'Name':

        for char in self.player_name:
            if not char.isspace() and not char.isalnum():
                raise ValueError(f"String can't have '{char}' in it")
        if not self.player_name:
            raise ValueError("String can't be empty")
        return self


def input_name(window: pygame.Surface, player: Name,
               state: str, point: dict[str, int]):

    if player.player_name == 'firsttime':
        try:
            player.player_name = ''

        except ValidationError as error:
            print(error.errors()[0]["msg"].replace("Value error, ", ""))

    points = (point['width'] // 2 - 550, point['height'] // 2 - 200)
    window.blit(GAME_IMAGES["blur"])
    window.blit(MENU_IMAGES["input_img"], points)

    font = pygame.font.Font(GAME_IMAGES['font'], 28)
    name_text = font.render(player.player_name, True, (242, 221, 176))

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            state = 'main'

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_BACKSPACE:
                
                player.player_name = player.player_name[:-1]
            elif event.key == pygame.K_ESCAPE:
                continue

            else:

                player.player_name += event.unicode
                window.blit(name_text, points)
    
    
        
    return state

name = 'wa'
print(name)
name = name[:-1]
print(name)