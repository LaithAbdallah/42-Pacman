from pydantic import BaseModel, Field, model_validator, ValidationError, ConfigDict
import pygame
from assets import MENU_IMAGES, GAME_IMAGES


class Name(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    player_name: str =  Field(min_length=1, max_length=10)

    @model_validator(mode='after')
    def validate_name(self) -> 'Name':

        for char in self.player_name:
            if not char.isspace() and not char.isalnum():
                raise ValueError(f"String can't have '{char}' in it")
        if not self.player_name:
            raise ValueError("String can't be empty")
        return self



def input_name(window: pygame.Surface,points: dict[str, int]):


    clock = pygame.time.Clock()


    player = Name(player_name='f1rs771m3')
    error_msg = "String can't be empty"

    
    points = (points['width'] // 2 - 550, points['height'] // 2 - 200)
    font = pygame.font.Font(GAME_IMAGES['font'], 80)
    error_font = pygame.font.Font(GAME_IMAGES['font'], 15)

    pygame.key.start_text_input()
    running = True
    while running:

      
        window.blit(GAME_IMAGES["blur"])
        window.blit(MENU_IMAGES["input_img"], points)
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.TEXTINPUT:

                try:
                    if player.player_name == 'f1rs771m3':
                        player.player_name = '' + event.text
                        error_msg = ''
                    else:
                        player.player_name = player.player_name + event.text
                except ValidationError as error:
                    error_msg = error.errors()[0]["msg"].replace("Value error, ", "")

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_BACKSPACE:
                    try:
                        player.player_name = player.player_name[:-1]
                    except ValidationError as error:
                                        error_msg = error.errors()[0]["msg"].replace("Value error, ", "")
                    else:
                        error_msg = ''

                elif event.key == pygame.K_ESCAPE:
                    continue

        if error_msg:
            error_text = error_font.render(error_msg, True, (255, 14, 14))

        name_text = font.render(player.player_name, True, (242, 221, 176))
        if player.player_name == 'f1rs771m3':
            name_text = font.render('', True, (242, 221, 176))
        window.blit(name_text, (points[0] + 280 - len(player.player_name * 12), points[1] + 120))
        if error_msg:
            window.blit(error_text, (points[0] + 250, points[1] + 220))
        pygame.display.update()
    
        clock.tick(60)

    return True
    
    
