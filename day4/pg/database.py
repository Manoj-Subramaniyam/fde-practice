#connect to dabase by creating a function with try and except, dabase details stored on .env
import psycopg
import os
from dotenv import load_dotenv
load_dotenv()

def connect_to_db():
    try:
        connection = psycopg.connect(
            os.getenv("DATABASE_URL")
        )
        return connection
    except Exception as e:
        print(f"Error connecting to database: {e}")
        return None