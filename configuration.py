from commentjson import load, JSONLibraryException


class Configuration:

    specs: dict[str, int | str] = {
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
        except FileNotFoundError:
            print("Config file doesn't exist. Clamping to safe defaults.")
        except JSONLibraryException:
            print("Wrong JSON format in config.json."
                  " Clamping to safe defaults.")

        for key, value in data.items():

            try:

                if type(value) is int:
                    cls.specs[key.lower()] = value

            except KeyError:
                pass
