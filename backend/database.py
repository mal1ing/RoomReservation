import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv

from sqlalchemy import URL

project_root = Path(__file__).resolve().parent.parent
load_dotenv(project_root / ".env")

def get_connection_settings():
    password = os.environ.get("POSTGRES_PASSWORD")
    if not password :
        raise RuntimeError(
            "프로젝트 .env에 POSTGRES_PASSWORD를 설정해주세요."
        )

    return {
        "host": "127.0.0.1",
        "port": 5432,
        "dbname": "room_reservation",
        "user": "room_app",
        "password": password,
    }

def get_connection():
    return psycopg.connect(
        **get_connection_settings(),
        connect_timeout=5
    )

def get_database_url():
    settings = get_connection_settings()

    return URL.create(
        drivername="postgresql+psycopg",
        username=settings["user"],
        password=settings["password"],
        host=settings["host"],
        port=settings["port"],
        database=settings["dbname"],
    )