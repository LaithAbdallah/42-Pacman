from commentjson import load, JSONLibraryException


class Configuration:
    """Holds the game settings shared across the project.

    Settings live in a class-level dict, so they are read directly from
    the class without creating an instance. Call `load_config` once at
    startup to override the defaults from `config.json`.

    Attributes:
        specs: Mapping of setting names to integer values. Defaults are
            lives, points_per_pacgum, points_per_super_pacgum,
            points_per_ghost, seed and level_max_time (in seconds).
    """

    specs: dict[str, int] = {
        "lives": 3,
        "points_per_pacgum": 10,
        "points_per_super_pacgum": 50,
        "points_per_ghost": 200,
        "seed": 42,
        "level_max_time": 150
    }

    @classmethod
    def load_config(cls, file_name: str) -> None:
        """Load settings from config.json into `specs`.

        Reads config.json from the current working directory. Keys are
        lowercased, and only integer values are applied; anything else
        is ignored. If the file is missing or contains invalid JSON, a
        message is printed and the default values are used.
        """

        data = dict()
        try:
            with open(file_name, 'r') as file:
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
