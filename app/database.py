import psycopg2
from psycopg2.extras import RealDictCursor
import time

def get_db():
    while True:
        try:
            conn = psycopg2.connect(
                host="db",
                database="imgclass",
                user="postgres",
                password="postgres",
                cursor_factory=RealDictCursor
            )
            cursor = conn.cursor()
            print("Database connected successfully!")
            return conn, cursor
        except Exception as error:
            print("DB connection failed:", error)
            time.sleep(2)
