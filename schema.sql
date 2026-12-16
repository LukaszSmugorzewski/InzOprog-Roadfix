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