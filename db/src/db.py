import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.ext.automap import automap_base
from sqlalchemy.orm import sessionmaker

load_dotenv()

DB_URL = (
    f"postgresql+psycopg://{os.environ['DB_USER']}:{os.environ['DB_PASSWORD']}"
    f"@{os.environ.get('DB_HOST', 'localhost')}/{os.environ.get('DB_NAME', 'ocdb')}"
)

engine = create_engine(DB_URL)

SessionLocal = sessionmaker(bind=engine)

# Automap
Base = automap_base()
Base.prepare(autoload_with=engine)

# Alias for easier access
Tables = Base.classes

# Vérification au démarrage
EXPECTED_TABLES = {"extrait_sirh", "extrait_sondage", "extrait_eval", "predictions"}
missing = EXPECTED_TABLES - set(Tables.keys())
if missing:
    raise RuntimeError(f"Tables manquantes dans la DB : {missing}")