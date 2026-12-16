from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from db import get_db


def znajdz_uzytkownika_po_telefonie(telefon):
    conn = get_db()
    try:
        return conn.execute(
            "SELECT * FROM uzytkownik WHERE numer_telefonu = ?",
            (telefon,),
        ).fetchone()
    finally:
        conn.close()


def uwierzytelnij_uzytkownika(telefon, haslo):
    user = znajdz_uzytkownika_po_telefonie(telefon)
    if not user or not check_password_hash(user["haslo_hash"], haslo):
        return None, "Błędny numer telefonu lub hasło."
    if not user["czy_zweryfikowany"]:
        return None, "Konto nie jest zweryfikowane kodem SMS."
    return user, None


def przygotuj_hash_hasla(haslo):
    return generate_password_hash(haslo)


def utworz_uzytkownika(telefon, email, haslo_hash):
    teraz = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conn = get_db()
    try:
        cur = conn.execute(
            """
            INSERT INTO uzytkownik (numer_telefonu, email, haslo_hash, czy_zweryfikowany, data_utworzenia)
            VALUES (?, ?, ?, 1, ?)
            """,
            (telefon, email, haslo_hash, teraz),
        )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


def zmien_haslo_uzytkownika(telefon, nowe_haslo):
    conn = get_db()
    try:
        conn.execute(
            "UPDATE uzytkownik SET haslo_hash = ? WHERE numer_telefonu = ?",
            (generate_password_hash(nowe_haslo), telefon),
        )
        conn.commit()
    finally:
        conn.close()


def uwierzytelnij_dyspozytora(login, haslo):
    conn = get_db()
    try:
        dysp = conn.execute(
            "SELECT * FROM dyspozytor WHERE login = ?",
            (login,),
        ).fetchone()
    finally:
        conn.close()

    if dysp and check_password_hash(dysp["haslo_hash"], haslo):
        return dysp
    return None