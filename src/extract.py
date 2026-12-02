from pathlib import Path
import pandas as pd
import logging

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"

def extract_all():
    csv_files = sorted(RAW_DIR.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(
            f"No CSV files found in {RAW_DIR}. Put the Olist CSV files in data/raw/."
        )

    dataframes = {}
    for file_path in csv_files:
        df = pd.read_csv(file_path)
        table_name = file_path.stem
        dataframes[table_name] = df
        logging.info("Extracted %s: %s rows, %s columns",
                     file_path.name, df.shape[0], df.shape[1])

    return dataframes

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    extracted = extract_all()
    print(f"Extracted {len(extracted)} CSV files.")
    for name, df in extracted.items():
        print(f"{name}: {df.shape}")
