import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

DB_URL = (
    f"postgresql+psycopg://{os.environ['DB_USER']}:{os.environ['DB_PASSWORD']}"
    f"@{os.environ.get('DB_HOST', 'localhost')}/{os.environ.get('DB_NAME', 'ocdb')}"
)

engine = create_engine(DB_URL)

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