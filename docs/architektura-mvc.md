# Architektura MVC – Roadfix v1.0

## 1. Przyjęty podział odpowiedzialności (MVC)
W wersji MVP 1.0 aplikacji Roadfix rozdzielono kod aplikacji z jednego pliku `app.py` na trzy warstwy zgodne z konwencją wzorca MVC dla Python + Flask + SQLite:

- **Model (`db.py`, `schema.sql`, `models/`)** – utrzymuje połączenie z bazą SQLite (`PRAGMA foreign_keys = ON`), wykonuje wyłącznie parametryzowane zapytania SQL oraz pilnuje reguł biznesowych (weryfikacja haseł, blokada duplikatów aktywnych zgłoszeń, atomowe przypisywanie lawet, walidacja statusów i natychmiastowa pseudonimizacja danych wrażliwych).
- **Widok (`templates/`, `static/`)** – szablony HTML (Jinja2) oraz arkusz stylów CSS odpowiedzialne wyłącznie za prezentację danych, formularze, walidację wspomagającą po stronie przeglądarki (GPS) i komunikaty (`flash`). Nie zawierają logiki SQL.
- **Kontroler (`controllers/` jako Flask Blueprints + cienki `app.py`)** – odbiera żądania HTTP (`GET`/`POST`), zarządza sesją (`session`), odczytuje pola z formularzy, wywołuje funkcje z modeli i wybiera odpowiedni szablon (`render_template`) lub przekierowanie (`redirect`).

## 2. Mapa plików projektu

| Plik / katalog | Warstwa MVC | Odpowiedzialność |
| :--- | :--- | :--- |
| `app.py` | Kontroler (start) | Tworzy instancję aplikacji Flask, ustawia `secret_key` i rejestruje Blueprinty `kierowca` oraz `dyspozytor`. |
| `db.py` | Model (warstwa bazy) | Zapewnia funkcję `get_db()` z `sqlite3.Row` i `PRAGMA foreign_keys = ON` oraz inicjalizację bazy ze schematu `schema.sql`. |
| `schema.sql` | Model (schemat) | Definicje tabel SQL (`uzytkownik`, `dyspozytor`, `laweta`, `zgloszenie`) wraz z kluczami PK i FK. |
| `init_db.py` | Narzędzie startowe | Skrypt uruchamiany lokalnie do utworzenia pliku `roadfix.db`, tabel oraz danych demonstracyjnych (`INSERT OR IGNORE`). |
| `models/uzytkownik.py` | Model (M) | Obsługa kont kierowców i dyspozytorów: logowanie, rejestracja, zmiana hasła (hashowanie przez `werkzeug.security`). |
| `models/zgloszenie.py` | Model (M) | Obsługa zgłoszeń i lawet: walidacja lokalizacji i pojazdu, blokada duplikatów, reguły przejść statusów, atomowe zajęcie/zwolnienie lawety oraz pseudonimizacja (`NULL`). |
| `controllers/kierowca.py` | Kontroler (C) | Blueprint `kierowca`: trasy `/`, `/w01`, `/wyloguj`, `/w02`, `/w03`. |
| `controllers/dyspozytor.py` | Kontroler (C) | Blueprint `dyspozytor`: trasy `/w04/login`, `/w04/wyloguj`, `/w04`. |
| `templates/base.html` | Widok (V) | Wspólny układ strony, pasek nawigacji i wyświetlanie komunikatów `flash`. |
| `templates/w01_auth.html` | Widok (V) | Ekran logowania, rejestracji z kodem SMS i resetu hasła kierowcy (W01). |
| `templates/w02_wezwanie.html` | Widok (V) | Formularz wezwania pomocy z banerem 112 i skryptem GPS (W02). |
| `templates/w03_status.html` | Widok (V) | Status aktywnego/zakończonego zgłoszenia z auto-odświeżaniem i komunikatem pseudonimizacji (W03). |
| `templates/w04_dyspozytor.html` | Widok (V) | Panel logowania i obsługi aktywnych zgłoszeń przez dyspozytora (W04). |
| `static/style.css` | Widok (V) | Style wizualne aplikacji (karty, przyciski, alerty). |

## 3. Przypisanie funkcji MVP (F01–F05) do plików MVC

| Funkcja | Model (M) | Kontroler (C) | Widok (V) | Warunek poprawności |
| :--- | :--- | :--- | :--- | :--- |
| **F01** Rejestracja SMS, logowanie, reset hasła | `models/uzytkownik.py` | `controllers/kierowca.py` (`/w01`, `/wyloguj`) | `w01_auth.html` | Poprawne dane lub 4-cyfrowy kod SMS logują/tworzą konto; duplikat numeru lub błędny kod zwracają komunikat błędu. |
| **F02** Lokalizacja (GPS lub adres ręczny) | `models/zgloszenie.py` | `controllers/kierowca.py` (`/w02`) | `w02_wezwanie.html` | Zapis wymaga poprawnych współrzędnych GPS lub niepustego adresu ręcznego; brak obu blokuje zapis. |
| **F03** Dane pojazdu i utworzenie zgłoszenia | `models/zgloszenie.py` | `controllers/kierowca.py` (`/w02`) | `w02_wezwanie.html`, `w03_status.html` | Komplet danych auta i brak aktywnego zgłoszenia zapisują rekord ze statusem `Oczekujące na dyspozytora`. |
| **F04** Panel dyspozytora, lawety i pseudonimizacja | `models/zgloszenie.py`, `models/uzytkownik.py` | `controllers/dyspozytor.py` (`/w04*`) | `w04_dyspozytor.html` | Blokada odrzucenia bez powodu i ze statusu `Laweta w drodze`, atomowe zajęcie/zwolnienie lawety, wyzerowanie (`NULL`) danych wrażliwych przy zamknięciu. |
| **F05** Status zgłoszenia kierowcy | `models/zgloszenie.py` | `controllers/kierowca.py` (`/w03`) | `w03_status.html` | Wyświetlenie aktualnego statusu i lawety; po zamknięciu ukrycie wyczyszczonych pól i pokazanie powodu odrzucenia. |

## 4. Przykładowy przepływ żądania (F03 – wysłanie zgłoszenia)
1. Przeglądarka wysyła formularz `POST /w02` z widoku `templates/w02_wezwanie.html`.
2. Kontroler `controllers/kierowca.py` (`w02_wezwanie`) sprawdza sesję kierowcy, odczytuje pola z `request.form` i przekazuje je do modelu `models/zgloszenie.py` (`utworz_zgloszenie`).
3. Model waliduje brak aktywnego duplikatu, lokalizację oraz dane pojazdu, po czym przez `db.py` wykonuje parametryzowany `INSERT INTO zgloszenie`.
4. Kontroler odbiera wynik z modelu: przy błędzie ustawia `flash` i renderuje `w02_wezwanie.html`, a przy sukcesie przekierowuje na `kierowca.w03_status`.
