from sqlalchemy.ext.automap import automap_base

from ui.src.config import settings


def make_db_url() -> str:
    return (
        f"postgresql+psycopg://{settings.db_user}:{settings.db_password}"
        f"@{settings.db_host}:{settings.db_port}"
        f"/{settings.db_name}"
    )


EXPECTED_TABLES = {"extrait_sirh", "extrait_sondage", "extrait_eval", "predictions"}


def get_tables(engine):
    Base = automap_base()
    Base.prepare(autoload_with=engine)

    missing = EXPECTED_TABLES - set(Base.classes.keys())
    if missing:
        raise RuntimeError(f"Tables manquantes dans la DB : {missing}")

    return Base.classes
