import sqlite3
import pandas as pd

DB_PATH = 'data/finance.db'

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            description TEXT,
            amount REAL NOT NULL,
            category TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()
    print("Database initialized")

def load_csv_to_db(csv_path='data/transactions.csv'):
    df = pd.read_csv(csv_path)
    conn = sqlite3.connect(DB_PATH)
    df.to_sql('transactions', conn, if_exists='replace', index=False)
    conn.close()
    print(f"Loaded {len(df)} transactions into database")

def query(sql):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(sql, conn)
    conn.close()
    return df

if __name__ == "__main__":
    init_db()
    load_csv_to_db()
    result = query("SELECT category, COUNT(*) as count, ROUND(SUM(amount),2) as total FROM transactions GROUP BY category ORDER BY total")
    print(result)