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
        # if not self.player_name:
        #     raise ValueError("String can't be empty")
        return self



def input_name(window: pygame.Surface,points: dict[str, int]):


    clock = pygame.time.Clock()

    try:
        player = Name(player_name='')
    except ValidationError as error:
        print(error.errors()[0]["msg"].replace("Value error, ", ""))
    
    points = (points['width'] // 2 - 550, points['height'] // 2 - 200)
    font = pygame.font.Font(GAME_IMAGES['font'], 80)

    pygame.key.start_text_input()
    running = True
    while running:

      
        window.blit(GAME_IMAGES["blur"])
        window.blit(MENU_IMAGES["input_img"], points)
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.TEXTINPUT:
                player.player_name += event.text

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_BACKSPACE:
                    player.player_name = player.player_name[:-1]
                elif event.key == pygame.K_ESCAPE:
                    continue
            
        name_text = font.render(player.player_name, True, (242, 221, 176))

        window.blit(name_text, (points[0] + 200 - len(player.player_name * 12), points[1] + 120))
        pygame.display.update()
    
        clock.tick(60)

    return True
    
    
