# Olist E-commerce ETL Pipeline

An independent portfolio project that extracts the public Olist Brazilian E-Commerce dataset from CSV files, performs basic data cleaning with Pandas, and loads the processed tables into PostgreSQL.

## Tech stack
- Python
- Pandas
- PostgreSQL
- SQLAlchemy
- python-dotenv
- Logging

## Pipeline flow
1. **Extract:** Reads every CSV file from `data/raw/`.
2. **Transform:** Standardizes column names, removes fully duplicated rows, preserves postal-code prefixes as text, and parses date/time columns.
3. **Load:** Loads each processed CSV into a PostgreSQL table.
4. **Logging:** Writes pipeline activity and errors to `logs/pipeline.log`.

## Project structure
```text
ecommerce-etl-pipeline/
├── data/
│   ├── raw/             # Put Olist source CSV files here (not committed)
│   └── processed/       # Generated cleaned CSV files (not committed)
├── logs/
├── sql/
│   └── analysis_queries.sql
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── main.py
├── .env.example
├── .gitignore
└── requirements.txt
```

## Setup

### 1. Download the dataset
Download the Olist Brazilian E-Commerce Public Dataset from Kaggle:
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Extract the CSV files into `data/raw/`.

### 2. Create and activate a virtual environment
```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Create a PostgreSQL database
Create a database named `olist_db` in PostgreSQL (or choose another name).

### 5. Configure the connection
Copy `.env.example` to `.env` and replace the placeholders:
```bash
cp .env.example .env
```

Example format:
```text
DATABASE_URL=postgresql+psycopg://USERNAME:PASSWORD@localhost:5432/olist_db
```

Do not commit `.env` or database passwords.

### 6. Run the pipeline
From the project root:
```bash
python -m src.main
```

The pipeline creates processed CSV files in `data/processed/` and loads one PostgreSQL table per source CSV.

## SQL analysis
Open `sql/analysis_queries.sql` in your PostgreSQL client to run example queries after a successful load.

## Important notes
- This is an independent portfolio project using a public dataset; it is not an official Olist production pipeline.
- The raw and processed CSV files are excluded from Git to keep the repository lightweight. Download the dataset separately using the Kaggle link above.
- The initial loader replaces the target tables on each run (`if_exists="replace"`). Use a dedicated development database.
- Review the generated tables and data types before using the data for production workloads.

## Author
Independent learning and portfolio project.
