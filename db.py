import os
import sqlite3
from datetime import datetime
from werkzeug.security import generate_password_hash

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "roadfix.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "schema.sql")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db():
    conn = get_db()
    try:
        with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
            conn.executescript(f.read())

        teraz = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Dane startowe (INSERT OR IGNORE – bezpieczne przy ponownym uruchomieniu)
        conn.execute(
            """
            INSERT OR IGNORE INTO uzytkownik
            (numer_telefonu, email, haslo_hash, czy_zweryfikowany, data_utworzenia)
            VALUES (?, ?, ?, ?, ?)
            """,
            ("+48600100200", "kierowca@example.com", generate_password_hash("haslo123"), 1, teraz),
        )

        conn.execute(
            """
            INSERT OR IGNORE INTO dyspozytor (login, haslo_hash, imie_nazwisko)
            VALUES (?, ?, ?)
            """,
            ("dyspozytor1", generate_password_hash("admin123"), "Jan Kowalski"),
        )

        lawety = [
            ("NO 12345", "Laweta standardowa (do 3.5t)", 1),
            ("NO 98765", "Laweta z wyciągarką", 1),
        ]
        conn.executemany(
            """
            INSERT OR IGNORE INTO laweta (nr_rejestracyjny, opis_pojazdu, czy_dostepna)
            VALUES (?, ?, ?)
            """,
            lawety,
        )

        conn.commit()
    finally:
        conn.close()