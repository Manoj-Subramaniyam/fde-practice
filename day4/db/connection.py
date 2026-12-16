#connect to DB

import psycopg
from dotenv import load_dotenv

load_dotenv()
print(os.getenv("DATABASE_URL"))
#use the DB connection string from environment variables
import os
def get_connection():
    print("Connecting to database...")
    conn=psycopg.connect(os.getenv("DATABASE_URL"))
    print("Database connection established.")
    return conn
