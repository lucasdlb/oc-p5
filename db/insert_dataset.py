import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

from db.src.clean_df_utils import clean_eval_df, clean_sirh_df, clean_sondage_df
from db.src.insert_utils import export_df_with_pk


def main():

    load_dotenv()

    eval_path = Path(os.getenv("EVAL_PATH"))
    sirh_path = Path(os.getenv("SIRH_PATH"))
    sondage_path = Path(os.getenv("SONDAGE_PATH"))

    # Load CSVs
    eval_df = pd.read_csv(eval_path)
    sirh_df = pd.read_csv(sirh_path)
    sondage_df = pd.read_csv(sondage_path)

    # Clean data
    eval_df = clean_eval_df(df=eval_df)
    sirh_df = clean_sirh_df(df=sirh_df)
    sondage_df = clean_sondage_df(df=sondage_df)

    # Table names from filenames
    eval_table_name = eval_path.stem
    sirh_table_name = sirh_path.stem
    sondage_table_name = sondage_path.stem

    # Database connection
    DB_URL = (
        f"postgresql+psycopg://{os.environ['DB_USER']}:{os.environ['DB_PASSWORD']}"
        f"@{os.environ.get('DB_HOST', 'localhost')}/{os.environ.get('DB_NAME', 'ocdb')}"
    )

    engine = create_engine(DB_URL)

    # Export
    export_df_with_pk(eval_df, eval_table_name, engine)
    export_df_with_pk(sirh_df, sirh_table_name, engine)
    export_df_with_pk(sondage_df, sondage_table_name, engine)


if __name__ == "__main__":
    main()
