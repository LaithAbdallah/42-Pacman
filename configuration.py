from commentjson import load


class Configuration:

    def __init__(self) -> None:
        self.config: dict[str, int | str] = {
            "highscore_filename": "highscores.txt", "lives": 3, "pacgum": 42,
            "points_per_pacgum": 10, "points_per_super_pacgum": 50,
            "points_per_ghost": 200, "seed": 42, "level_max_time": 90
        }


    def load_config(self) -> bool:

        data = dict()
        try:
            with open('config.json', 'r') as file:
                data = load(file)
        except Exception:
            print("Wrong Json Format.")
            return False

        for key, value in data.items():

            try:
                self.config[key.lower()] = value
            except KeyError:
                pass

        return True

    def validate_config(self) -> bool:

        for key, value in self.config.items():
            if key == "highscore_filename":
                if not type(value) is str:
                    return False
            else:
                if not type(value) is int:
                    return False
        return True


class ConfigError(Exception):
    pass
