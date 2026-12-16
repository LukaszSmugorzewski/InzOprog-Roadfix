import random
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.uzytkownik import (
    znajdz_uzytkownika_po_telefonie,
    uwierzytelnij_uzytkownika,
    przygotuj_hash_hasla,
    utworz_uzytkownika,
    zmien_haslo_uzytkownika,
)
from models.zgloszenie import (
    pobierz_aktywne_zgloszenie,
    pobierz_ostatnie_zgloszenie_z_laweta,
    utworz_zgloszenie,
)

kierowca_bp = Blueprint("kierowca", __name__)


@kierowca_bp.route("/")
def index():
    return redirect(url_for("kierowca.w01_auth"))


@kierowca_bp.route("/w01", methods=["GET", "POST"])
def w01_auth():
    if request.method == "POST":
        akcja = request.form.get("akcja")

        if akcja == "logowanie":
            telefon = request.form.get("numer_telefonu", "").strip()
            haslo = request.form.get("haslo", "")
            user, blad = uwierzytelnij_uzytkownika(telefon, haslo)
            if blad:
                flash(blad, "error")
            else:
                session["uzytkownik_id"] = user["id"]
                session["uzytkownik_tel"] = user["numer_telefonu"]
                aktywne = pobierz_aktywne_zgloszenie(user["id"])
                return redirect(url_for("kierowca.w03_status" if aktywne else "kierowca.w02_wezwanie"))

        elif akcja == "rejestracja_start":
            telefon = request.form.get("numer_telefonu", "").strip()
            email = request.form.get("email", "").strip()
            haslo = request.form.get("haslo", "")

            if not (telefon and email and haslo):
                flash("Uzupełnij wszystkie pola rejestracji.", "error")
            elif znajdz_uzytkownika_po_telefonie(telefon):
                flash("Konto na ten numer telefonu już istnieje.", "error")
            else:
                kod = str(random.randint(1000, 9999))
                session["reg_dane"] = {
                    "telefon": telefon,
                    "email": email,
                    "haslo_hash": przygotuj_hash_hasla(haslo),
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
                user_id = utworz_uzytkownika(dane["telefon"], dane["email"], dane["haslo_hash"])
                session.pop("reg_dane", None)
                session["uzytkownik_id"] = user_id
                session["uzytkownik_tel"] = dane["telefon"]
                flash("Konto utworzone i zweryfikowane.", "info")
                return redirect(url_for("kierowca.w02_wezwanie"))

        elif akcja == "reset_start":
            telefon = request.form.get("numer_telefonu", "").strip()
            if not znajdz_uzytkownika_po_telefonie(telefon):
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
                zmien_haslo_uzytkownika(dane["telefon"], nowe_haslo)
                session.pop("reset_dane", None)
                flash("Hasło zostało zmienione. Możesz się zalogować.", "info")

    return render_template(
        "w01_auth.html",
        oczekuje_kod_reg="reg_dane" in session,
        oczekuje_kod_reset="reset_dane" in session,
    )


@kierowca_bp.route("/wyloguj")
def wyloguj():
    session.pop("uzytkownik_id", None)
    session.pop("uzytkownik_tel", None)
    flash("Wylogowano kierowcę.", "info")
    return redirect(url_for("kierowca.w01_auth"))


@kierowca_bp.route("/w02", methods=["GET", "POST"])
def w02_wezwanie():
    if "uzytkownik_id" not in session:
        flash("Zaloguj się, aby wezwać pomoc.", "error")
        return redirect(url_for("kierowca.w01_auth"))

    aktywne = pobierz_aktywne_zgloszenie(session["uzytkownik_id"])

    if request.method == "POST":
        if aktywne:
            flash("Masz już jedno aktywne zgłoszenie.", "error")
            return redirect(url_for("kierowca.w03_status"))

        sukces, blad = utworz_zgloszenie(
            uzytkownik_id=session["uzytkownik_id"],
            lat_str=request.form.get("szerokosc_gps", "").strip(),
            lng_str=request.form.get("dlugosc_gps", "").strip(),
            adres=request.form.get("adres_reczny", "").strip(),
            marka=request.form.get("marka_pojazdu", "").strip(),
            kolor=request.form.get("kolor_pojazdu", "").strip(),
            rejestracja=request.form.get("nr_rejestracyjny_pojazdu", "").strip(),
        )
        if sukces:
            return redirect(url_for("kierowca.w03_status"))
        flash(blad, "error")

    return render_template("w02_wezwanie.html", aktywne=aktywne)


@kierowca_bp.route("/w03")
def w03_status():
    if "uzytkownik_id" not in session:
        flash("Zaloguj się, aby sprawdzić status zgłoszenia.", "error")
        return redirect(url_for("kierowca.w01_auth"))

    zgloszenie = pobierz_ostatnie_zgloszenie_z_laweta(session["uzytkownik_id"])
    return render_template("w03_status.html", zgloszenie=zgloszenie)