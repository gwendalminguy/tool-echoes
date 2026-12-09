"""
analyze.py
Module containing functions to analyze the history database.
"""
from database import fetch_all, fetch_value


# ---------- VERIFIICATION ----------

def check_data(year: str) -> bool:
    """
    Checks if the history has at least one listen for the year.

    Return: True if there is, False otherwise.
    """
    return bool(fetch_value("""
        SELECT EXISTS (
            SELECT 1
            FROM listen
            WHERE strftime('%Y', date) = ?
        )
    """, (year,)))


# ---------- TOPS ----------

def top_titles(year: str, limit: int):
    """
    Computes the most listened titles ordered by decreasing occurences.

    Return: list of rows, up to `limit` rows (title, artist, times).
    """
    return fetch_all("""
        SELECT title, artist, COUNT(title) AS times
        FROM listen
        WHERE strftime('%Y', date) = ?
        GROUP BY artist, title
        ORDER BY times DESC
        LIMIT ?
    """, (year, limit))


def top_artists(year: str, limit: int):
    """
    Computes the most listened artists ordered by decreasing total duration.

    Return: list of rows, up to `limit` rows (artist, length).
    """
    return fetch_all("""
        SELECT artist, SUM(duration) AS length
        FROM listen
        WHERE strftime('%Y', date) = ?
        GROUP BY artist
        ORDER BY length DESC
        LIMIT ?
    """, (year, limit))


def top_genres(year: str, limit: int):
    """
    Computes the most listened genres ordered by decreasing total duration.

    Return: list of rows, up to `limit` rows (genre, length).
    """
    return fetch_all("""
        SELECT genre, SUM(duration) AS length
        FROM listen
        WHERE strftime('%Y', date) = ?
        GROUP BY genre
        ORDER BY length DESC
        LIMIT ?
    """, (year, limit))


def top_albums(year: str, limit: int):
    """
    Computes the most listened albums ordered by decreasing total duration.

    Return: list of rows, up to `limit` rows (album, artist, length).
    """
    return fetch_all("""
        SELECT album, artist, SUM(duration) AS length
        FROM listen
        WHERE strftime('%Y', date) = ?
        GROUP BY artist, album
        ORDER BY length DESC
        LIMIT ?
    """, (year, limit))


# ---------- COUNTS ----------

def total_unique_titles(year: str):
    """
    Counts the distinct titles listened.

    Return: total count of unique titles.
    """
    return fetch_value("""
        SELECT COUNT(title)
        FROM (
            SELECT DISTINCT title, artist
            FROM listen
            WHERE strftime('%Y', date) = ?
        )
    """, (year,))


def total_unique_artists(year: str):
    """
    Counts the distinct artists listened.

    Return: total count of unique artists.
    """
    return fetch_value("""
        SELECT COUNT(DISTINCT artist)
        FROM listen
        WHERE strftime('%Y', date) = ?
    """, (year,))


def total_unique_genres(year: str):
    """
    Counts the distinct genres listened.

    Return: total count of unique genres.
    """
    return fetch_value("""
        SELECT COUNT(DISTINCT genre)
        FROM listen
        WHERE strftime('%Y', date) = ?
    """, (year,))


def total_unique_albums(year: str):
    """
    Counts the distinct albums listened.

    Return: total count of unique albums.
    """
    return fetch_value("""
        SELECT COUNT(*)
        FROM (
            SELECT DISTINCT album, artist
            FROM listen
            WHERE strftime('%Y', date) = ?
        )
    """, (year,))


def average_daily_count(year: str):
    """
    Computes the average number of listens per day.

    Return: average daily count.
    """
    return fetch_value("""
        SELECT AVG(count)
        FROM (
            SELECT COUNT(*) AS count
            FROM listen
            WHERE strftime('%Y', date) = ?
            GROUP BY DATE(date)
        )
    """, (year,))


def average_monthly_count(year: str):
    """
    Computes the average number of listens per month.

    Return: average monthly count.
    """
    return fetch_value("""
        SELECT AVG(count) FROM (
            SELECT COUNT(*) AS count
            FROM listen
            WHERE strftime('%Y', date) = ?
            GROUP BY strftime('%m', date)
        )
    """, (year,))


def total_count(year: str):
    """
    Computes all the listens of the year.

    Return: total count.
    """
    return fetch_value("""
        SELECT COUNT(*)
        FROM listen
        WHERE strftime('%Y', date) = ?
    """, (year,))


# ---------- DURATIONS ----------

def average_daily_duration(year: str):
    """
    Computes the average listening duration per day.

    Return: average daily duration in seconds.
    """
    return fetch_value("""
        SELECT AVG(daily_duration)
        FROM (
            SELECT SUM(duration) AS daily_duration
            FROM listen
            WHERE strftime('%Y', date) = ?
            GROUP BY DATE(date)
        )
    """, (year,))


def average_monthly_duration(year: str):
    """
    Computes the average listening duration per month.

    Return: average monthly duration in seconds.
    """
    return fetch_value("""
        SELECT AVG(monthly_duration)
        FROM (
            SELECT SUM(duration) AS monthly_duration
            FROM listen
            WHERE strftime('%Y', date) = ?
            GROUP BY strftime('%m', date)
        )
    """, (year,))


def total_duration(year: str):
    """
    Sums the duration of all the listens of the year.

    Return: total duration in seconds.
    """
    return fetch_value("""
        SELECT SUM(duration)
        FROM listen
        WHERE strftime('%Y', date) = ?
    """, (year,))


# ---------- MONTHS ----------

def monthly_top_artist(year: str):
    """
    Finds the most listened artist (by duration) of each month.

    Return: artist, duration and date of monthly top artist.
    """
    return fetch_all("""
        SELECT artist, duration, month
        FROM (
            SELECT artist, SUM(duration) AS duration, strftime('%Y-%m', date) AS month, ROW_NUMBER() OVER (
                PARTITION BY strftime('%Y-%m', date)
                ORDER BY SUM(duration) DESC
            ) AS rank
            FROM listen
            WHERE strftime('%Y', date) = ?
            GROUP BY month, artist
        )
        WHERE rank = 1
        ORDER BY month;
    """, (year,))


def monthly_total(year: str):
    """
    Computes the listen count and total duration of each month.

    Return: monthly total count, duration and date.
    """
    return fetch_all("""
        SELECT COUNT(*) AS count, SUM(duration) AS duration, strftime('%Y-%m', date) AS month
        FROM listen
        WHERE strftime('%Y', date) = ?
        GROUP BY month
        ORDER BY month
    """, (year,))


def daily_average(year: str):
    """
    Computes the average daily count and duration for each month.

    Return: daily average count, duration and date.
    """
    return fetch_all("""
        SELECT AVG(total_count) AS average_daily_count, AVG(total_duration) AS average_daily_duration, strftime('%Y-%m', day) AS month
        FROM (
            SELECT COUNT(*) AS total_count, SUM(duration) AS total_duration, strftime('%Y-%m-%d', date) AS day
            FROM listen
            WHERE strftime('%Y', date) = ?
            GROUP BY day
        )
        GROUP BY month
        ORDER BY month;
    """, (year,))


# ---------- DAYS ----------

def daily_top_artist(year: str):
    """
    Finds the most listened artist (by duration) of each day.

    Return: artist, duration and date of daily top artist.
    """
    return fetch_all("""
        SELECT artist, duration, day
        FROM (
            SELECT artist, SUM(duration) AS duration, strftime('%Y-%m-%d', date) AS day, ROW_NUMBER() OVER (
                PARTITION BY strftime('%Y-%m-%d', date)
                ORDER BY SUM(duration) DESC
            ) AS rank
            FROM listen
            WHERE strftime('%Y', date) = ?
            GROUP BY day, artist
        )
        WHERE rank = 1
        ORDER BY day;
    """, (year,))


def daily_total(year: str):
    """
    Computes the listen count and total duration of each day.

    Return: daily total count, duration and date.
    """
    return fetch_all("""
        SELECT COUNT(*) AS count, SUM(duration) AS duration, strftime('%Y-%m-%d', date) AS day
        FROM listen
        WHERE strftime('%Y', date) = ?
        GROUP BY day
        ORDER BY day
    """, (year,))
