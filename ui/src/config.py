from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv()


class UiSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

    # API
    hgf_api_token: str
    api_url: str = "https://lucas-dlb-oc-p5-ml-api.hf.space"

    # DB — dupliqué pour éviter le couplage avec db/
    db_user: str
    db_password: str
    db_host: str = "localhost"
    db_port: int = 5432
    db_name: str = "oc_p5_db"


settings = UiSettings()
