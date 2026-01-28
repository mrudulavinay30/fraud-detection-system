import sqlite3
import pandas as pd

DB_PATH = "customer_history.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            customer_id TEXT,
            amount REAL,
            timestamp TEXT,
            merchant_id TEXT,
            category TEXT,
            gender TEXT,
            age_group TEXT,
            zipcodeOri TEXT,
            zipMerchant TEXT
        )
    ''')

    conn.commit()
    conn.close()


def get_history(customer_id):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(
        "SELECT * FROM transactions WHERE customer_id = ?", conn, params=(customer_id,)
    )
    conn.close()
    return df


def add_transaction(tx):
    conn = sqlite3.connect(DB_PATH)
    pd.DataFrame([tx]).to_sql("transactions", conn, if_exists="append", index=False)
    conn.close()
