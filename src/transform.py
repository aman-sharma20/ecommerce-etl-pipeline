from pathlib import Path
import pandas as pd
import logging

ROOT = Path(__file__).resolve().parents[1]
PROCESSED_DIR = ROOT / "data" / "processed"

def transform_dataframe(df: pd.DataFrame, table_name: str) -> pd.DataFrame:
    result = df.copy()

    # Standardize column names.
    result.columns = [
        str(column).strip().lower().replace(" ", "_")
        for column in result.columns
    ]

    # Remove fully duplicated records, but keep rows with missing values.
    before = len(result)
    result = result.drop_duplicates()
    removed = before - len(result)

    # Keep Brazilian postal-code prefixes as text and preserve leading zeroes.
    for column in result.columns:
        if "zip_code_prefix" in column:
            result[column] = (
                result[column].astype("string").str.replace(r"\.0$", "", regex=True).str.zfill(5)
            )

    # Parse date/time-like columns. Invalid values become null (NaT).
    for column in result.columns:
        if "date" in column or "timestamp" in column:
            result[column] = pd.to_datetime(result[column], errors="coerce")

    logging.info("%s: removed %s duplicate rows; final shape %s",
                 table_name, removed, result.shape)
    return result

def transform_all(dataframes: dict) -> dict:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    transformed = {}

    for table_name, df in dataframes.items():
        clean_df = transform_dataframe(df, table_name)
        output_path = PROCESSED_DIR / f"{table_name}.csv"
        clean_df.to_csv(output_path, index=False)
        logging.info("Saved processed file: %s", output_path.name)
        transformed[table_name] = clean_df

    return transformed
if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s: %(message)s"
    )

    from src.extract import extract_all

    data = extract_all()
    transform_all(data)

    print("Transformation completed successfully!")