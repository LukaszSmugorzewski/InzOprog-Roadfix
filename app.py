import random
import sqlite3
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "roadfix-dev-secret-key"
DB_PATH = "roadfix.db"

STATUSY = [
    "Oczekujące na dyspozytora",
    "Przyjęte",
    "Oczekujące na sprzęt",
    "Laweta w drodze",
    "Zakończone",
    "Odrzucone",
]


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def aktywne_zgloszenie_uzytkownika(conn, uzytkownik_id):
    return conn.execute(
        """
        SELECT * FROM zgloszenie
        WHERE uzytkownik_id = ? AND status NOT IN ('Zakończone', 'Odrzucone')
        ORDER BY id DESC LIMIT 1
        """,
        (uzytkownik_id,),
    ).fetchone()


@app.route("/")
def index():
    return redirect(url_for("w01_auth"))


# --- W01: Logowanie, Rejestracja (kod SMS), Reset hasła (F01) ---
@app.route("/w01", methods=["GET", "POST"])
def w01_auth():
    if request.method == "POST":
        akcja = request.form.get("akcja")
        conn = get_db()

        if akcja == "logowanie":
            telefon = request.form.get("numer_telefonu", "").strip()
            haslo = request.form.get("haslo", "")
            user = conn.execute(
                "SELECT * FROM uzytkownik WHERE numer_telefonu = ?", (telefon,)
            ).fetchone()

            if user and check_password_hash(user["haslo_hash"], haslo):
                if not user["czy_zweryfikowany"]:
                    flash("Konto nie jest zweryfikowane kodem SMS.", "error")
                else:
                    session["uzytkownik_id"] = user["id"]
                    session["uzytkownik_tel"] = user["numer_telefonu"]
                    aktywne = aktywne_zgloszenie_uzytkownika(conn, user["id"])
                    conn.close()
                    return redirect(url_for("w03_status" if aktywne else "w02_wezwanie"))
            else:
                flash("Błędny numer telefonu lub hasło.", "error")

        elif akcja == "rejestracja_start":
            telefon = request.form.get("numer_telefonu", "").strip()
            email = request.form.get("email", "").strip()
            haslo = request.form.get("haslo", "")

            if not (telefon and email and haslo):
                flash("Uzupełnij wszystkie pola rejestracji.", "error")
            else:
                istnieje = conn.execute(
                    "SELECT id FROM uzytkownik WHERE numer_telefonu = ?", (telefon,)
                ).fetchone()
                if istnieje:
                    flash("Konto na ten numer telefonu już istnieje.", "error")
                else:
                    kod = str(random.randint(1000, 9999))
                    session["reg_dane"] = {
                        "telefon": telefon,
                        "email": email,
                        "haslo_hash": generate_password_hash(haslo),
                        "kod": kod,
                    }
                    print(f"[SMS DEMO - Rejestracja] Kod dla {telefon}: {kod}")
                    flash(f"Wysłano kod SMS (tryb lokalny – Twój kod: {kod}). Wpisz go poniżej.", "info")

        elif akcja == "rejestracja_potwierdz":
            wpisany_kod = request.form.get("kod_sms", "").strip()
            dane = session.get("reg_dane")
            if not dane or wpisany_kod != dane["kod"]:
                flash("Kod SMS jest nieprawidłowy.", "error")
            else:
                teraz = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                cur = conn.execute(
                    """
                    INSERT INTO uzytkownik (numer_telefonu, email, haslo_hash, czy_zweryfikowany, data_utworzenia)
                    VALUES (?, ?, ?, 1, ?)
                    """,
                    (dane["telefon"], dane["email"], dane["haslo_hash"], teraz),
                )
                conn.commit()
                session.pop("reg_dane", None)
                session["uzytkownik_id"] = cur.lastrowid
                session["uzytkownik_tel"] = dane["telefon"]
                conn.close()
                flash("Konto utworzone i zweryfikowane.", "info")
                return redirect(url_for("w02_wezwanie"))

        elif akcja == "reset_start":
            telefon = request.form.get("numer_telefonu", "").strip()
            user = conn.execute(
                "SELECT id FROM uzytkownik WHERE numer_telefonu = ?", (telefon,)
            ).fetchone()
            if not user:
                flash("Nie znaleziono konta o podanym numerze telefonu.", "error")
            else:
                kod = str(random.randint(1000, 9999))
                session["reset_dane"] = {"telefon": telefon, "kod": kod}
                print(f"[SMS DEMO - Reset hasła] Kod dla {telefon}: {kod}")
                flash(f"Kod resetu SMS (tryb lokalny: {kod}).", "info")

        elif akcja == "reset_potwierdz":
            wpisany_kod = request.form.get("kod_sms", "").strip()
            nowe_haslo = request.form.get("nowe_haslo", "")
            dane = session.get("reset_dane")
            if not dane or wpisany_kod != dane["kod"] or not nowe_haslo:
                flash("Nieprawidłowy kod SMS lub puste hasło.", "error")
            else:
                conn.execute(
                    "UPDATE uzytkownik SET haslo_hash = ? WHERE numer_telefonu = ?",
                    (generate_password_hash(nowe_haslo), dane["telefon"]),
                )
                conn.commit()
                session.pop("reset_dane", None)
                flash("Hasło zostało zmienione. Możesz się zalogować.", "info")

        conn.close()

    return render_template(
        "w01_auth.html",
        oczekuje_kod_reg="reg_dane" in session,
        oczekuje_kod_reset="reset_dane" in session,
    )


@app.route("/wyloguj")
def wyloguj():
    session.pop("uzytkownik_id", None)
    session.pop("uzytkownik_tel", None)
    flash("Wylogowano kierowcę.", "info")
    return redirect(url_for("w01_auth"))


# --- W02: Formularz wezwania pomocy (F02, F03) ---
@app.route("/w02", methods=["GET", "POST"])
def w02_wezwanie():
    if "uzytkownik_id" not in session:
        flash("Zaloguj się, aby wezwać pomoc.", "error")
        return redirect(url_for("w01_auth"))

    conn = get_db()
    aktywne = aktywne_zgloszenie_uzytkownika(conn, session["uzytkownik_id"])

    if request.method == "POST":
        if aktywne:
            flash("Masz już jedno aktywne zgłoszenie.", "error")
            conn.close()
            return redirect(url_for("w03_status"))

        lat_str = request.form.get("szerokosc_gps", "").strip()
        lng_str = request.form.get("dlugosc_gps", "").strip()
        adres = request.form.get("adres_reczny", "").strip()
        marka = request.form.get("marka_pojazdu", "").strip()
        kolor = request.form.get("kolor_pojazdu", "").strip()
        rejestracja = request.form.get("nr_rejestracyjny_pojazdu", "").strip()

        lat, lng = None, None
        if lat_str and lng_str:
            try:
                lat = float(lat_str)
                lng = float(lng_str)
            except ValueError:
                flash("Niepoprawny format współrzędnych GPS.", "error")
                conn.close()
                return render_template("w02_wezwanie.html", aktywne=None)

        if not ((lat is not None and lng is not None) or adres):
            flash("Uzupełnij lokalizację (GPS lub adres ręczny) oraz wszystkie dane pojazdu.", "error")
        elif not (marka and kolor and rejestracja):
            flash("Uzupełnij lokalizację oraz wszystkie dane pojazdu.", "error")
        else:
            teraz = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            conn.execute(
                """
                INSERT INTO zgloszenie (
                    uzytkownik_id, szerokosc_gps, dlugosc_gps, adres_reczny,
                    marka_pojazdu, kolor_pojazdu, nr_rejestracyjny_pojazdu,
                    status, data_utworzenia
                ) VALUES (?, ?, ?, ?, ?, ?, ?, 'Oczekujące na dyspozytora', ?)
                """,
                (
                    session["uzytkownik_id"],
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
            conn.close()
            return redirect(url_for("w03_status"))

    conn.close()
    return render_template("w02_wezwanie.html", aktywne=aktywne)


# --- W03: Status aktywnego zgłoszenia (F05) ---
@app.route("/w03")
def w03_status():
    if "uzytkownik_id" not in session:
        flash("Zaloguj się, aby sprawdzić status zgłoszenia.", "error")
        return redirect(url_for("w01_auth"))

    conn = get_db()
    zgloszenie = conn.execute(
        """
        SELECT z.*, l.nr_rejestracyjny AS laweta_rejestracja, l.opis_pojazdu AS laweta_opis
        FROM zgloszenie z
        LEFT JOIN laweta l ON z.laweta_id = l.id
        WHERE z.uzytkownik_id = ?
        ORDER BY z.id DESC LIMIT 1
        """,
        (session["uzytkownik_id"],),
    ).fetchone()
    conn.close()
    return render_template("w03_status.html", zgloszenie=zgloszenie)


# --- W04: Panel dyspozytora (F04) ---
@app.route("/w04/login", methods=["POST"])
def w04_login():
    login = request.form.get("login", "").strip()
    haslo = request.form.get("haslo", "")
    conn = get_db()
    dysp = conn.execute("SELECT * FROM dyspozytor WHERE login = ?", (login,)).fetchone()
    conn.close()

    if dysp and check_password_hash(dysp["haslo_hash"], haslo):
        session["dyspozytor_id"] = dysp["id"]
        session["dyspozytor_nazwa"] = dysp["imie_nazwisko"]
    else:
        flash("Błędny login lub hasło dyspozytora.", "error")
    return redirect(url_for("w04_dyspozytor"))


@app.route("/w04/wyloguj")
def w04_wyloguj():
    session.pop("dyspozytor_id", None)
    session.pop("dyspozytor_nazwa", None)
    flash("Wylogowano dyspozytora.", "info")
    return redirect(url_for("w04_dyspozytor"))


@app.route("/w04", methods=["GET", "POST"])
def w04_dyspozytor():
    if "dyspozytor_id" not in session:
        return render_template("w04_dyspozytor.html", zalogowany=False)

    conn = get_db()

    if request.method == "POST":
        zgl_id = int(request.form.get("zgloszenie_id"))
        nowy_status = request.form.get("status")
        laweta_id_raw = request.form.get("laweta_id", "").strip()
        nowa_laweta_id = int(laweta_id_raw) if laweta_id_raw else None
        powod = request.form.get("powod_odrzucenia", "").strip()

        zgl = conn.execute("SELECT * FROM zgloszenie WHERE id = ?", (zgl_id,)).fetchone()
        if zgl and zgl["status"] not in ("Zakończone", "Odrzucone"):
            obecny_status = zgl["status"]
            stara_laweta_id = zgl["laweta_id"]

            # Reguły walidacji z F04
            if nowy_status == "Odrzucone" and obecny_status == "Laweta w drodze":
                flash("Nie można odrzucić zgłoszenia, gdy laweta jest już w drodze.", "error")
            elif nowy_status == "Odrzucone" and not powod:
                flash("Przy odrzuceniu zgłoszenia musisz podać powód.", "error")
            elif nowy_status == "Laweta w drodze" and not nowa_laweta_id:
                flash("Aby ustawić status 'Laweta w drodze', wybierz dostępną lawetę.", "error")
            elif nowy_status in ("Zakończone", "Odrzucone"):
                # Zamknięcie: zwolnienie lawety + pseudonimizacja danych wrażliwych (NULL)
                if stara_laweta_id:
                    conn.execute(
                        "UPDATE laweta SET czy_dostepna = 1 WHERE id = ?", (stara_laweta_id,)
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
                    (nowy_status, session["dyspozytor_id"], powod or None, teraz, zgl_id),
                )
                conn.commit()
                flash("Zaktualizowano status zgłoszenia.", "info")
            else:
                blad_lawety = False
                if nowa_laweta_id != stara_laweta_id:
                    if nowa_laweta_id:
                        # Atomowe zajęcie wybranej lawety
                        cur = conn.execute(
                            "UPDATE laweta SET czy_dostepna = 0 WHERE id = ? AND czy_dostepna = 1",
                            (nowa_laweta_id,),
                        )
                        if cur.rowcount == 0:
                            blad_lawety = True
                            flash("Wybrana laweta została już zajęta przez inne zgłoszenie.", "error")
                    if not blad_lawety and stara_laweta_id:
                        # Zwolnienie poprzedniej lawety przy zamianie lub odpięciu
                        conn.execute(
                            "UPDATE laweta SET czy_dostepna = 1 WHERE id = ?", (stara_laweta_id,)
                        )

                if not blad_lawety:
                    conn.execute(
                        """
                        UPDATE zgloszenie
                        SET status = ?, dyspozytor_id = ?, laweta_id = ?, powod_odrzucenia = ?
                        WHERE id = ?
                        """,
                        (
                            nowy_status,
                            session["dyspozytor_id"],
                            nowa_laweta_id,
                            powod or None,
                            zgl_id,
                        ),
                    )
                    conn.commit()
                    flash("Zaktualizowano status zgłoszenia.", "info")

        conn.close()
        return redirect(url_for("w04_dyspozytor"))

    # Tylko aktywne zgłoszenia (zamknięte znikają z panelu W04)
    aktywne_zgloszenia = conn.execute(
        """
        SELECT z.*, u.numer_telefonu AS telefon
        FROM zgloszenie z
        JOIN uzytkownik u ON z.uzytkownik_id = u.id
        WHERE z.status NOT IN ('Zakończone', 'Odrzucone')
        ORDER BY z.id DESC
        """
    ).fetchall()

    lawety = conn.execute("SELECT * FROM laweta ORDER BY id").fetchall()
    conn.close()

    return render_template(
        "w04_dyspozytor.html",
        zalogowany=True,
        zgloszenia=aktywne_zgloszenia,
        lawety=lawety,
        statusy=STATUSY,
    )


if __name__ == "__main__":
    app.run(debug=True)