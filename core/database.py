"""
database.py
Module containing functions to access the history database.
"""
import os
import sqlite3

from collections.abc import Sequence
from contextlib import closing
from typing import Any

DB_PATH = os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", "data", "history.db")


def connect() -> sqlite3.Connection:
    """
    Opens a connection to the history database.
    """
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def fetch_all(query: str, params: Sequence[Any] = ()) -> list[sqlite3.Row]:
    """
    Runs a read query.

    Return: list of rows.
    """
    with closing(connect()) as connection:
        return connection.execute(query, params).fetchall()


def fetch_value(query: str, params: Sequence[Any] = ()) -> Any:
    """
    Runs a read query returning a single value.

    Return: the value or None.
    """
    with closing(connect()) as connection:
        return connection.execute(query, params).fetchone()[0]


def execute(query: str, params: Sequence[Any] = ()) -> None:
    """
    Runs a write query and commits it.
    """
    with closing(connect()) as connection, connection:
        connection.execute(query, params)
