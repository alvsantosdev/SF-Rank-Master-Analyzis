
import pandas as pd
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

CSV_PATH = BASE_DIR / 'data' / 'raw' / 'sf6_matches_04_27.csv'
DB_PATH = BASE_DIR / 'data' / 'Processed' / 'sf.db'


DB_PATH.parent.mkdir(parents=True, exist_ok=True)

df_matches = pd.read_csv(CSV_PATH, low_memory=False)

df_matches.drop_duplicates(inplace=True)

conn = sqlite3.connect(DB_PATH)

try:
    df_matches.to_sql(
        'matches',
        conn,
        if_exists='replace',
        index=False
    )
    print("Gravação concluída!")
finally:
    conn.close()



