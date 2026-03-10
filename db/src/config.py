from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv()

class DbSettings(BaseSettings):

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    data_dir:str
    eval_filename:str = 'extrait_eval.csv'
    sirh_filename:str = 'extrait_sirh.csv'
    sondage_filename:str = 'extrait_sondage.csv'

    db_user: str
    db_password: str
    db_host: str = "localhost"
    db_port: int = 5432
    db_name: str = "oc_p5_db"

settings = DbSettings()
