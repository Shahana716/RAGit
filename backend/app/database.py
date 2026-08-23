import os

import psycopg
from dotenv import load_dotenv


load_dotenv()


DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://ragit:ragit_password@localhost:5432/ragit_db"
)


def get_connection():
    return psycopg.connect(DATABASE_URL)