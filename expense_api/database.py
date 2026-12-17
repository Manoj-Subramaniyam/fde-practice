    # load .env with load_dotenv, read DATABASE_URL, and
    #    give get_connection() which returns
    #    psycopg.connect(DATABASE_URL, row_factory=dict_row)
import os
from dotenv import load_dotenv
import psycopg

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

def get_connection():
    return psycopg.connect(DATABASE_URL, row_factory=psycopg.rows.dict_row)