import logging

from sqlalchemy import create_engine, text

from app import make_db_url, setup_logging

setup_logging()
logger = logging.getLogger(__name__)


def create_predictions_table(engine):
    with engine.connect() as conn:
        conn.execute(text("""
            DROP TABLE IF EXISTS predictions;

            CREATE TABLE IF NOT EXISTS predictions (
                id_employee   INT PRIMARY KEY,
                probability   FLOAT NOT NULL,
                prediction    INTEGER NOT NULL,
                created_at    TIMESTAMP DEFAULT NOW()
            );
        """))
        conn.commit()
    logger.info("Table 'predictions' créée")


if __name__ == "__main__":
    engine = create_engine(make_db_url())
    create_predictions_table(engine)
