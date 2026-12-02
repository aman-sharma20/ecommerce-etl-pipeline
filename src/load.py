from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os
import logging

ROOT = Path(__file__).resolve().parents[1]
PROCESSED_DIR = ROOT / "data" / "processed"

def load_all():
    load_dotenv(ROOT / ".env")
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise ValueError(
            "DATABASE_URL is missing. Create a .env file using .env.example."
        )

    engine = create_engine(database_url)

    csv_files = sorted(PROCESSED_DIR.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError("No processed CSV files found. Run the transform step first.")

    with engine.begin() as connection:
        for file_path in csv_files:
            df = pd.read_csv(file_path)
            table_name = file_path.stem
            df.to_sql(
                name=table_name,
                con=connection,
                if_exists="replace",
                index=False,
                chunksize=1000,
                method="multi"
            )
            logging.info("Loaded %s rows into table %s", len(df), table_name)

    logging.info("Database load completed.")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s: %(message)s")
    load_all()
