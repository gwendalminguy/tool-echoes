"""
database.py
Module containing functions to access the history database.
"""
import os
import sqlite3

from contextlib import closing

DB_PATH = os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", "data", "history.db")


def connect():
    """
    Opens a connection to the history database.
    """
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def fetch_all(query, params=()):
    """
    Runs a read query.

    Return: list of rows.
    """
    with closing(connect()) as connection:
        return connection.execute(query, params).fetchall()


def fetch_value(query, params=()):
    """
    Runs a read query returning a single value.

    Return: the value (None if the query computes nothing, e.g. AVG of no row).
    """
    with closing(connect()) as connection:
        return connection.execute(query, params).fetchone()[0]


def execute(query, params=()):
    """
    Runs a write query and commits it.
    """
    with closing(connect()) as connection, connection:
        connection.execute(query, params)
