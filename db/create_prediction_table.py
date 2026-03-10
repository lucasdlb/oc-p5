
from sqlalchemy import create_engine, text

from db.src.db_connexion_utils import make_db_url

engine = create_engine(make_db_url())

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

print("✅ Table 'predictions' créée")