from pydantic import BaseModel, Field, model_validator, ValidationError


class Name(BaseModel):

    player_name: str =  Field(min_length=1, max_length=10)

    @model_validator(mode='after')
    def validate_name(self) -> 'Name':

        for char in self.player_name:
            if not char.isspace() and not char.isalnum():
                raise ValueError(f"String can't have '{char}' in it")
        return self



def enter_name(name: str) -> bool:

    try:
        new_player = Name(player_name=name)

    except ValidationError as error:
        print(error.errors()[0]["msg"].replace("Value error, ", ""))

