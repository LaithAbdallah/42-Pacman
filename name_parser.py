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


def input_name(window: pygame.Surface, player_name: Name,
               state: str, point: dict[str, int]):
    window.blit(GAME_IMAGES["blur"])
    window.blit(MENU_IMAGES["input_img"], (point['width'] // 2 - 280, point['height'] // 2 - 50))
    try:
        new_player = Name(player_name=player_name.player_name)

    except ValidationError as error:
        print(error.errors()[0]["msg"].replace("Value error, ", ""))
