from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.uzytkownik import uwierzytelnij_dyspozytora
from models.zgloszenie import (
    STATUSY,
    pobierz_aktywne_dla_dyspozytora,
    pobierz_lawety,
    zaktualizuj_zgloszenie,
)

dyspozytor_bp = Blueprint("dyspozytor", __name__)


@dyspozytor_bp.route("/w04/login", methods=["POST"])
def w04_login():
    login = request.form.get("login", "").strip()
    haslo = request.form.get("haslo", "")
    dysp = uwierzytelnij_dyspozytora(login, haslo)

    if dysp:
        session["dyspozytor_id"] = dysp["id"]
        session["dyspozytor_nazwa"] = dysp["imie_nazwisko"]
    else:
        flash("Błędny login lub hasło dyspozytora.", "error")
    return redirect(url_for("dyspozytor.w04_dyspozytor"))


@dyspozytor_bp.route("/w04/wyloguj")
def w04_wyloguj():
    session.pop("dyspozytor_id", None)
    session.pop("dyspozytor_nazwa", None)
    flash("Wylogowano dyspozytora.", "info")
    return redirect(url_for("dyspozytor.w04_dyspozytor"))


@dyspozytor_bp.route("/w04", methods=["GET", "POST"])
def w04_dyspozytor():
    if "dyspozytor_id" not in session:
        return render_template("w04_dyspozytor.html", zalogowany=False)

    if request.method == "POST":
        zgl_id = int(request.form.get("zgloszenie_id"))
        nowy_status = request.form.get("status")
        laweta_id_raw = request.form.get("laweta_id", "").strip()
        nowa_laweta_id = int(laweta_id_raw) if laweta_id_raw else None
        powod = request.form.get("powod_odrzucenia", "").strip()

        sukces, komunikat = zaktualizuj_zgloszenie(
            zgl_id=zgl_id,
            dyspozytor_id=session["dyspozytor_id"],
            nowy_status=nowy_status,
            nowa_laweta_id=nowa_laweta_id,
            powod=powod,
        )
        flash(komunikat, "info" if sukces else "error")
        return redirect(url_for("dyspozytor.w04_dyspozytor"))

    return render_template(
        "w04_dyspozytor.html",
        zalogowany=True,
        zgloszenia=pobierz_aktywne_dla_dyspozytora(),
        lawety=pobierz_lawety(),
        statusy=STATUSY,
    )