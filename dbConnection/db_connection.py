import configparser
from pathlib import Path


def load_db_config():
    config = configparser.ConfigParser()
    project_root = Path(__file__).resolve().parents[1]
    db_config_file_path = project_root / "dbConfig" / "db_config.ini"

    if not db_config_file_path.exists():
        raise FileNotFoundError(
            "Database config not found. Copy dbConfig/db_config.example.ini "
            "to dbConfig/db_config.ini and update it with local credentials."
        )

    # Reading the .ini file to get db config data
    config.read(db_config_file_path)

    # If mysql key is not found in the db_config.ini file, raise KeyError
    if "mysql" not in config:
        raise KeyError("Section [mysql] is not found in db_config.ini")

    # return the db creds
    return {
        "host": config["mysql"]["host"],
        "user": config["mysql"]["user"],
        "password": config["mysql"]["password"],
        "database": config["mysql"]["database"]
    }


# print(load_db_config())
