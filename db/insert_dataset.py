import logging
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

from db.src.clean_df_utils import clean_eval_df, clean_sirh_df, clean_sondage_df
from db.src.config import settings
from db.src.config_logging import setup_logging
from db.src.db_connexion_utils import make_db_url
from db.src.insert_utils import export_df_with_pk

load_dotenv()

setup_logging()
logger = logging.getLogger(__name__)


def insert_employee_db_table(engine):

    eval_path = Path(settings.data_dir) / settings.eval_filename
    sirh_path = Path(settings.data_dir) / settings.sirh_filename
    sondage_path = Path(settings.data_dir) / settings.sondage_filename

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

    # Export
    export_df_with_pk(eval_df, eval_table_name, engine)
    export_df_with_pk(sirh_df, sirh_table_name, engine)
    export_df_with_pk(sondage_df, sondage_table_name, engine)


if __name__ == "__main__":
    # Database connection
    engine = create_engine(make_db_url())
    insert_employee_db_table(engine)
