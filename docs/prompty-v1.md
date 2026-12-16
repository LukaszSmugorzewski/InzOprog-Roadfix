## 1. Wykorzystywane narzędzia AI
- **Łukasz Smugorzewski:** Gemini (plan bezpłatny)
- **Wojciech Żyra:** bezpłatny czat AI (generowanie szkieletu, bazy SQLite i logiki Flask)

## 2. Najważniejsze prompty użyte w trakcie prac

### P1 – Wybór technologii
- **Cel:** Dobór prostego, bezpłatnego zestawu technologii możliwego do lokalnego uruchomienia przez obie osoby.
- **Kluczowy prompt:** Przekazano treść `README.md` oraz `docs/roadmap-v1.md` (widoki W01–W04, tabele bazy, funkcje F01–F05) z prośbą o porównanie dwóch lekkich zestawów lokalnych bez zewnętrznych płatnych usług.
- **Decyzja zespołu:** Początkowo rozważano React + Node.js + SQLite, jednak po porównaniu złożoności uruchomienia zespół zdecydował się na **Python 3 + Flask + HTML/CSS/JS + SQLite (`sqlite3`)**. Umożliwiło to start całej aplikacji jednym serwerem oraz realizację ekranów kierowcy (W01–W03) jako responsywnego widoku webowego (mobile-first) bez konfiguracji emulatorów Androida/iOS.

### P2 i P3 – Szkielet aplikacji i widoki W01–W04
- **Cel:** Zbudowanie struktury projektu Flask (`app.py`, `templates/`, `static/`, `requirements.txt`, `.gitignore`) i odwzorowanie widoków ze szkiców.
- **Kluczowy prompt:** Wygenerowanie widoków `w01_auth.html`, `w02_wezwanie.html`, `w03_status.html` oraz `w04_dyspozytor.html` z komunikatami błędów, banerem ostrzegawczym **112** w W02, obsługą geolokalizacji w JS oraz formularzami zmiany statusu w W04.

### P4 – Baza danych SQLite i inicjalizacja
- **Cel:** Zastąpienie danych tymczasowych trwałym zapisem w lokalnym pliku `roadfix.db`.
- **Kluczowy prompt:** Utworzenie osobnego skryptu `init_db.py` z tabelami `uzytkownik`, `dyspozytor`, `laweta`, `zgloszenie`, obsługą `PRAGMA foreign_keys = ON`, zapytaniami parametryzowanymi, hashowaniem haseł (`werkzeug.security`) oraz idempotentnym (`INSERT OR IGNORE`) dodawaniem kont testowych i dwóch lawet.

### P5 – Funkcjonalności MVP (F01–F05)
- **Cel:** Implementacja pełnego obiegu zgłoszenia zgodnie z `docs/roadmap-v1.md`.
- **Kluczowe założenia przekazane do AI:**
  - F01: rejestracja z lokalnie symulowanym 4-cyfrowym kodem SMS, logowanie telefon + hasło, reset hasła kodem SMS.
  - F02/F03: pobieranie GPS lub wpisanie adresu ręcznego (lub wskazówki przy GPS), walidacja po stronie serwera oraz blokada tworzenia drugiego aktywnego zgłoszenia.
  - F04: panel dyspozytora z oznaczaniem nowych wezwań (`NOWE`), auto-odświeżaniem, walidacją przejść (zakaz odrzucenia ze statusu `Laweta w drodze`, wymagany powód odrzucenia), atomowym zajęciem lawety (`UPDATE laweta SET czy_dostepna = 0 WHERE id = ? AND czy_dostepna = 1`) oraz natychmiastową pseudonimizacją danych wrażliwych (`NULL` dla GPS, adresu i numeru rejestracyjnego) przy statusach `Zakończone` i `Odrzucone`.
  - F05: ekran statusu kierowcy z auto-odświeżaniem, ręcznym przyciskiem odświeżania i widokiem końcowym bez wyczyszczonych danych wrażliwych.

### P6 i P7 – Przegląd kodu, poprawki i plan testów
- **Cel:** Weryfikacja spójności wygenerowanego kodu z `docs/roadmap-v1.md` przed publikacją i uruchomieniem na obu komputerach.

## 3. Własne poprawki i decyzje wprowadzone po weryfikacji kodu
1. **Naprawa pomylonych szablonów W03 i W04:** Podczas integracji plików wykryto, że właściwy szablon panelu dyspozytora trafił omyłkowo do `w03_status.html`, a w `w04_dyspozytor.html` została starsza wersja bez ekranu logowania i z błędną nazwą kolumny (`l.opis` zamiast `l.opis_pojazdu`). Przeniesiono kod dyspozytora do `templates/w04_dyspozytor.html` i napisano brakujący widok `templates/w03_status.html` z obsługą automatycznego odświeżania (co 12 s), komunikatu o braku sieci, pseudonimizacji oraz wskazówki o kontakcie z Assistance przy odrzuceniu.
2. **Poprawka zwalniania lawety w `app.py`:** W pierwotnej logice F04 odpięcie lawety (wybór opcji `-- brak --`) lub zmiana lawety bezpośrednio przy zamykaniu zgłoszenia nie zawsze przywracała flagę `czy_dostepna = 1`. Poprawiono warunek w trasie `/w04`, aby każda zmiana, odpięcie lub zamknięcie zgłoszenia prawidłowo zwalniało poprzednią lawetę.
3. **Porządki w repozytorium i `.gitignore`:** Zmieniono nazwę pliku z `roadfix.gitignore` na właściwe `.gitignore` oraz wykluczono z repozytorium środowisko `.venv/` i lokalny plik bazy `roadfix.db`, tak aby każda osoba tworzyła bazę lokalnie skryptem `init_db.py`.
4. **Spójność pseudonimizacji:** Zachowano klucz `uzytkownik_id` w tabeli `zgloszenie` po zamknięciu obsługi, dzięki czemu kierowca nadal widzi status końcowy i powód odrzucenia w W03, podczas gdy wrażliwe pola (`szerokosc_gps`, `dlugosc_gps`, `adres_reczny`, `nr_rejestracyjny_pojazdu`) są czyszczone wartością `NULL`.
