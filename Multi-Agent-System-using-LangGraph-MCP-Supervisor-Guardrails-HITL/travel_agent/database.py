import os
from urllib.parse import urlsplit

import psycopg
from langgraph.checkpoint.postgres import PostgresSaver
from psycopg.rows import dict_row


def get_database_url() -> str:
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise ValueError(
            "DATABASE_URL is missing. "
            "Please add your local PostgreSQL connection URL to .env"
        )

    if "sslmode=" not in database_url:
        hostname = urlsplit(database_url).hostname
        if hostname and hostname.lower() in {"localhost", "127.0.0.1", "::1"}:
            return database_url

        separator = "&" if "?" in database_url else "?"
        database_url = f"{database_url}{separator}sslmode=require"

    return database_url


def create_checkpointer() -> PostgresSaver:
    connection = psycopg.connect(
        get_database_url(),
        autocommit=True,
        row_factory=dict_row,
    )
    checkpointer = PostgresSaver(connection)
    checkpointer.setup()
    return checkpointer