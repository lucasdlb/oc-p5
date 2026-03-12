import logging

from sqlalchemy import create_engine, text

from db.src.config_logging import setup_logging
from db.src.db_connexion_utils import make_db_url

setup_logging()
logger = logging.getLogger(__name__)


def create_predictions_table(engine):
    with engine.connect() as conn:
        conn.execute(text("DROP TABLE IF EXISTS predictions"))
        conn.execute(text("""
            CREATE TABLE predictions (
                id_employee   INT PRIMARY KEY,
                probability   FLOAT NOT NULL,
                prediction    INTEGER NOT NULL,
                warnings_msg  TEXT,
                created_at    TIMESTAMP DEFAULT NOW()
            );
        """))
        conn.commit()
    logger.info("Table 'predictions' créée")


if __name__ == "__main__":
    engine = create_engine(make_db_url())
    create_predictions_table(engine)
