#connect to DB

import psycopg
import dotenv
dotenv.load_dotenv()

#use the DB connection string from environment variables
import os
def get_connection():
    return psycopg.connect(os.getenv("DATABASE_URL"))