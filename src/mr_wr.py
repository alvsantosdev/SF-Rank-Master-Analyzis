import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / 'data' / 'Processed' / 'sf.db'
SQL_PATH = BASE_DIR / 'sql' / 'mr_wr.sql'
FIGURE_PATH = BASE_DIR / 'reports' / 'figure'/ 'winrateUMaster.png'

conn = sqlite3.connect(DB_PATH)

with open(SQL_PATH) as f:
    query = f.read()

df = pd.read_sql(query, conn)

picks_char = (df['p1_char'].value_counts( )).add(df['p2_char'].value_counts( ), fill_value=0)

rate = { }

for character in picks_char.index:

    char = df[(df['p1_char'] == character) & (df['p1_result'] == 'True')]

    wins = char['p1_char'].value_counts()


    char = df[(df['p2_char'] == character) & (df['p2_result'] == 'True')]

    wins += char['p2_char'].value_counts()

    win_rate = ((wins / picks_char[character]) * 100).round(2)

    rate[character] = win_rate[character]


rate_order =  dict(sorted(rate.items(), key=lambda item: item[1], reverse=False))

fig, ax = plt.subplots(figsize=(10 , 6))

bars = ax.barh(
    rate_order.keys(),
    rate_order.values()

)
ax.bar_label(
        bars,
        padding=5
)
ax.set_title('winrate_character_UMaster')
ax.set_xlabel('Percentage (%)')
ax.set_ylabel('Char')
ax.grid(axis="x", alpha=0.3)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.savefig(FIGURE_PATH)



