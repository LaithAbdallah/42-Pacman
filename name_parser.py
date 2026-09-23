from pydantic import (BaseModel, Field,  model_validator,
                      ValidationError, ConfigDict)
import pygame
from assets import MENU_IMAGES, GAME_IMAGES
from game import get_score
import json


class Name(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    player_name: str = Field(max_length=10)

    @model_validator(mode='after')
    def validate_name(self) -> 'Name':

        for char in self.player_name:
            if not char.isspace() and not char.isalnum():
                raise ValueError(f"String can't have '{char}' in it")
        if not self.player_name:
            raise ValueError("String can't be empty")
        return self


def save_score(player: Name) -> None:
    with open("highscores.json", "r+") as file:
        data = json.load(file)
        file.seek(0)
        data[f"{player.player_name.strip()}"] = get_score()
        json.dump(data, file, indent=4)
        file.truncate()


def input_name(window: pygame.Surface, points: dict[str, int],
               win_loss: str) -> bool:

    valid = False
    clock = pygame.time.Clock()
    player = Name(player_name=' ')

    try:
        player.player_name = player.player_name[:-1]
    except Exception:
        error_msg = "String can't be empty"

    point = (points['width'] // 2 - 550, points['height'] // 2 - 200)
    font = pygame.font.Font(GAME_IMAGES['font'], 80)
    text_font = pygame.font.Font(GAME_IMAGES['font'], 42)
    error_font = pygame.font.Font(GAME_IMAGES['font'], 15)
    name_input = text_font.render(f"""   You {win_loss}\nEnter Your Name""",
                                  True, (183, 215, 194))
    pygame.key.start_text_input()
    running = True
    while running:

        window.blit(GAME_IMAGES["blur"])
        window.blit(MENU_IMAGES["input_img"], point)
        window.blit(name_input, (point[0] + 250, point[1] - 100))

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.TEXTINPUT:

                try:
                    player.player_name = player.player_name + event.text
                    error_msg = ''
                except ValidationError as error:
                    error_msg = (error.errors()[0]["msg"]
                                 .replace("Value error, ", ""))
                    valid = False
                else:
                    valid = True

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_BACKSPACE:
                    try:
                        player.player_name = player.player_name[:-1]
                        error_msg = ''

                    except ValidationError as error:
                        error_msg = (error.errors()[0]["msg"]
                                     .replace("Value error, ", ""))
                        valid = False
                    else:
                        error_msg = ''
                        valid = True

                elif event.key == pygame.K_RETURN:
                    if valid:
                        save_score(player)
                        return True
                elif event.key == pygame.K_ESCAPE:
                    continue

        if error_msg:
            error_text = error_font.render(error_msg, True, (255, 14, 14))

        name_text = font.render(player.player_name, True, (242, 221, 176))
        window.blit(name_text, (point[0] + 350 - len(player.player_name * 20),
                                point[1] + 120))
        if error_msg:
            window.blit(error_text, (point[0] + 250, point[1] + 220))
        pygame.display.update()

        clock.tick(60)

    return True
