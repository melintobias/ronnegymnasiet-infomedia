import os

import mysql.connector
from dotenv import load_dotenv

load_dotenv()  # Läser in .env


def get_db():
    """Öppnar en anslutning till MariaDB med uppgifterna i .env."""
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
    )
