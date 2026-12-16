import sqlite3
from datetime import datetime
from werkzeug.security import generate_password_hash

DB_PATH = "roadfix.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    cur = conn.cursor()

    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS uzytkownik (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            numer_telefonu TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL,
            haslo_hash TEXT NOT NULL,
            czy_zweryfikowany INTEGER NOT NULL DEFAULT 0,
            data_utworzenia TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS dyspozytor (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            login TEXT NOT NULL UNIQUE,
            haslo_hash TEXT NOT NULL,
            imie_nazwisko TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS laweta (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nr_rejestracyjny TEXT NOT NULL UNIQUE,
            opis_pojazdu TEXT NOT NULL,
            czy_dostepna INTEGER NOT NULL DEFAULT 1
        );

        CREATE TABLE IF NOT EXISTS zgloszenie (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            uzytkownik_id INTEGER NOT NULL,
            dyspozytor_id INTEGER,
            laweta_id INTEGER,
            szerokosc_gps REAL,
            dlugosc_gps REAL,
            adres_reczny TEXT,
            marka_pojazdu TEXT NOT NULL,
            kolor_pojazdu TEXT NOT NULL,
            nr_rejestracyjny_pojazdu TEXT,
            status TEXT NOT NULL,
            powod_odrzucenia TEXT,
            data_utworzenia TEXT NOT NULL,
            data_zakonczenia TEXT,
            FOREIGN KEY (uzytkownik_id) REFERENCES uzytkownik(id),
            FOREIGN KEY (dyspozytor_id) REFERENCES dyspozytor(id),
            FOREIGN KEY (laweta_id) REFERENCES laweta(id)
        );
        """
    )

    teraz = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Dane startowe (INSERT OR IGNORE – bezpieczne przy ponownym uruchomieniu)
    cur.execute(
        """
        INSERT OR IGNORE INTO uzytkownik
        (numer_telefonu, email, haslo_hash, czy_zweryfikowany, data_utworzenia)
        VALUES (?, ?, ?, ?, ?)
        """,
        ("+48600100200", "kierowca@example.com", generate_password_hash("haslo123"), 1, teraz),
    )

    cur.execute(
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
    cur.executemany(
        """
        INSERT OR IGNORE INTO laweta (nr_rejestracyjny, opis_pojazdu, czy_dostepna)
        VALUES (?, ?, ?)
        """,
        lawety,
    )

    conn.commit()
    conn.close()
    print("Baza danych roadfix.db została zainicjalizowana.")
    print("Konto kierowcy demo:   +48600100200 / haslo123")
    print("Konto dyspozytora:     dyspozytor1 / admin123")


if __name__ == "__main__":
    init_db()