from sqlalchemy.ext.automap import automap_base

EXPECTED_TABLES = {"extrait_sirh", "extrait_sondage", "extrait_eval", "predictions"}


def get_tables(engine):
    Base = automap_base()
    Base.prepare(autoload_with=engine)

    missing = EXPECTED_TABLES - set(Base.classes.keys())
    if missing:
        raise RuntimeError(f"Tables manquantes dans la DB : {missing}")

    return Base.classes
