from analytics import load_data
from pathlib import Path
import sqlite3
import pandas as pd
with sqlite3.connect(':memory:') as con:
    load_data()[0].to_sql('customers',con,index=False)
    for query in Path(__file__).with_name('analysis.sql').read_text().split(';'):
        if query.strip(): print(pd.read_sql_query(query,con).to_string(index=False), '\n')
