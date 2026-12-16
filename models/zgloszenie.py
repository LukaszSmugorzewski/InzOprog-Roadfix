from datetime import datetime
from db import get_db

STATUSY = [
    "Oczekujące na dyspozytora",
    "Przyjęte",
    "Oczekujące na sprzęt",
    "Laweta w drodze",
    "Zakończone",
    "Odrzucone",
]


def pobierz_aktywne_zgloszenie(uzytkownik_id):
    conn = get_db()
    try:
        return conn.execute(
            """
            SELECT * FROM zgloszenie
            WHERE uzytkownik_id = ? AND status NOT IN ('Zakończone', 'Odrzucone')
            ORDER BY id DESC LIMIT 1
            """,
            (uzytkownik_id,),
        ).fetchone()
    finally:
        conn.close()


def pobierz_ostatnie_zgloszenie_z_laweta(uzytkownik_id):
    conn = get_db()
    try:
        return conn.execute(
            """
            SELECT z.*, l.nr_rejestracyjny AS laweta_rejestracja, l.opis_pojazdu AS laweta_opis
            FROM zgloszenie z
            LEFT JOIN laweta l ON z.laweta_id = l.id
            WHERE z.uzytkownik_id = ?
            ORDER BY z.id DESC LIMIT 1
            """,
            (uzytkownik_id,),
        ).fetchone()
    finally:
        conn.close()


def utworz_zgloszenie(uzytkownik_id, lat_str, lng_str, adres, marka, kolor, rejestracja):
    if pobierz_aktywne_zgloszenie(uzytkownik_id):
        return False, "Masz już jedno aktywne zgłoszenie."

    lat, lng = None, None
    if lat_str and lng_str:
        try:
            lat = float(lat_str)
            lng = float(lng_str)
        except ValueError:
            return False, "Niepoprawny format współrzędnych GPS."

    if not ((lat is not None and lng is not None) or adres):
        return False, "Uzupełnij lokalizację (GPS lub adres ręczny) oraz wszystkie dane pojazdu."

    if not (marka and kolor and rejestracja):
        return False, "Uzupełnij lokalizację oraz wszystkie dane pojazdu."

    teraz = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conn = get_db()
    try:
        conn.execute(
            """
            INSERT INTO zgloszenie (
                uzytkownik_id, szerokosc_gps, dlugosc_gps, adres_reczny,
                marka_pojazdu, kolor_pojazdu, nr_rejestracyjny_pojazdu,
                status, data_utworzenia
            ) VALUES (?, ?, ?, ?, ?, ?, ?, 'Oczekujące na dyspozytora', ?)
            """,
            (
                uzytkownik_id,
                lat,
                lng,
                adres or None,
                marka,
                kolor,
                rejestracja,
                teraz,
            ),
        )
        conn.commit()
        return True, None
    finally:
        conn.close()


def pobierz_aktywne_dla_dyspozytora():
    conn = get_db()
    try:
        return conn.execute(
            """
            SELECT z.*, u.numer_telefonu AS telefon
            FROM zgloszenie z
            JOIN uzytkownik u ON z.uzytkownik_id = u.id
            WHERE z.status NOT IN ('Zakończone', 'Odrzucone')
            ORDER BY z.id DESC
            """
        ).fetchall()
    finally:
        conn.close()


def pobierz_lawety():
    conn = get_db()
    try:
        return conn.execute("SELECT * FROM laweta ORDER BY id").fetchall()
    finally:
        conn.close()


def zaktualizuj_zgloszenie(zgl_id, dyspozytor_id, nowy_status, nowa_laweta_id, powod):
    if nowy_status not in STATUSY:
        return False, "Nieprawidłowy status zgłoszenia."

    conn = get_db()
    try:
        zgl = conn.execute("SELECT * FROM zgloszenie WHERE id = ?", (zgl_id,)).fetchone()
        if not zgl or zgl["status"] in ("Zakończone", "Odrzucone"):
            return False, "Zgłoszenie nie istnieje lub jest już zamknięte."

        obecny_status = zgl["status"]
        stara_laweta_id = zgl["laweta_id"]

        # Reguły walidacji F04
        if nowy_status == "Odrzucone" and obecny_status == "Laweta w drodze":
            return False, "Nie można odrzucić zgłoszenia, gdy laweta jest już w drodze."
        if nowy_status == "Odrzucone" and not powod:
            return False, "Przy odrzuceniu zgłoszenia musisz podać powód."
        if nowy_status == "Laweta w drodze" and not nowa_laweta_id:
            return False, "Aby ustawić status 'Laweta w drodze', wybierz dostępną lawetę."

        if nowy_status in ("Zakończone", "Odrzucone"):
            # Zwolnienie przypisanej lawety + pseudonimizacja danych wrażliwych (NULL)
            if stara_laweta_id:
                conn.execute(
                    "UPDATE laweta SET czy_dostepna = 1 WHERE id = ?",
                    (stara_laweta_id,),
                )
            teraz = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            conn.execute(
                """
                UPDATE zgloszenie
                SET status = ?, dyspozytor_id = ?, powod_odrzucenia = ?,
                    data_zakonczenia = ?, szerokosc_gps = NULL, dlugosc_gps = NULL,
                    adres_reczny = NULL, nr_rejestracyjny_pojazdu = NULL
                WHERE id = ?
                """,
                (
                    nowy_status,
                    dyspozytor_id,
                    powod if nowy_status == "Odrzucone" else None,
                    teraz,
                    zgl_id,
                ),
            )
            conn.commit()
            return True, "Zaktualizowano status zgłoszenia."

        # Aktualizacja aktywnego zgłoszenia + atomowe zajęcie/zwolnienie lawety
        if nowa_laweta_id != stara_laweta_id:
            if nowa_laweta_id:
                cur = conn.execute(
                    "UPDATE laweta SET czy_dostepna = 0 WHERE id = ? AND czy_dostepna = 1",
                    (nowa_laweta_id,),
                )
                if cur.rowcount == 0:
                    conn.rollback()
                    return False, "Wybrana laweta została już zajęta przez inne zgłoszenie."
            if stara_laweta_id:
                conn.execute(
                    "UPDATE laweta SET czy_dostepna = 1 WHERE id = ?",
                    (stara_laweta_id,),
                )

        conn.execute(
            """
            UPDATE zgloszenie
            SET status = ?, dyspozytor_id = ?, laweta_id = ?, powod_odrzucenia = NULL
            WHERE id = ?
            """,
            (nowy_status, dyspozytor_id, nowa_laweta_id, zgl_id),
        )
        conn.commit()
        return True, "Zaktualizowano status zgłoszenia."
    finally:
        conn.close()