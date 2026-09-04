from commentjson import load


class Configuration:

    config: dict[str, int | str] = {
        "highscore_filename": "highscores.txt",
        "lives": 3,
        "pacgum": 42,
        "points_per_pacgum": 10,
        "points_per_super_pacgum": 50,
        "points_per_ghost": 200,
        "seed": 42,
        "level_max_time": 90
    }

    @classmethod
    def load_config(cls) -> None:

        data = dict()
        try:
            with open('config.json', 'r') as file:
                data = load(file)
        except Exception:
            print("Wrong Json Format. Clamping to safe defaults")

        for key, value in data.items():

            try:

                if key == "highscore_filename":
                    if type(value) is str:
                        cls.config[key.lower()] = value

                else:
                    if type(value) is int:
                        cls.config[key.lower()] = value

            except KeyError:
                pass
