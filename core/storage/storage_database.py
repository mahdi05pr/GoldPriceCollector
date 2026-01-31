import pyodbc
from datetime import datetime

Connection_String = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=GoldPriceDB;"
    "Trusted_Connection=yes;"
)


def get_connection():
    return pyodbc.connect(Connection_String)


def save_to_db(info):
    date_str = info["date"]
    time_str = info["time"]
    price = info["price"]
    cursor = None
    conn = None
    try:
        price_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        price_time = datetime.strptime(time_str, "%H:%M:%S").time()

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
                       INSERT INTO GoldPrices (price_date,
                                               price_time,
                                               price)
                       VALUES (?, ?, ?)
                       """,
            price,
            price_date,
            price_time,
        )
        conn.commit()

    except Exception as e:
        print(f"DATADASE ERORR: {e}")
        raise

    finally:
        if conn is not None:
            cursor.close()
        if cursor is not None:
            conn.close()
