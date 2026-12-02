from pathlib import Path
import logging
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.extract import extract_all
from src.transform import transform_all
from src.load import load_all

def run_pipeline():
    log_dir = ROOT / "logs"
    log_dir.mkdir(exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s: %(message)s",
        handlers=[
            logging.FileHandler(log_dir / "pipeline.log", encoding="utf-8"),
            logging.StreamHandler()
        ],
        force=True
    )

    logging.info("ETL pipeline started")
    extracted_data = extract_all()
    transform_all(extracted_data)
    load_all()
    logging.info("ETL pipeline completed successfully")

if __name__ == "__main__":
    try:
        run_pipeline()
    except Exception:
        logging.exception("ETL pipeline failed")
        raise
