# Inżynieria promptów i refaktoryzacja do MVC – Roadfix v1.0

**Data prac:** 16.12.2026  
**Zespół:** Łukasz Smugorzewski, Wojciech Żyra  
**Użyty czat AI:** Gemini (plan bezpłatny)  
**Stos technologiczny:** Python 3, Flask 3.1.0, SQLite (`sqlite3`), HTML/CSS/JS

---

## 1. Porównanie promptu ogólnego i precyzyjnego (poprawka promptu)

### Prompt ogólny (przed poprawką)
> „Przerób naszą aplikację Roadfix we Flasku na MVC i zrób wersję 1.0.”

**Co było źle / czego brakowało:**
- Brak kontekstu (aktualne pliki z Lab 03, istniejący schemat `roadfix.db`, nazwy widoków W01–W04 i funkcji F01–F05).
- Brak ograniczenia zakresu (ryzyko utraty działających reguł biznesowych, np. atomowego zajęcia lawety i pseudonimizacji).
- Brak definicji struktury wyjściowej, przykładów wejścia/wyjścia oraz kryterium sprawdzenia.

### Prompt precyzyjny (po poprawce według zasad sekcji 1)
> **Kontekst:** Projekt Roadfix (Python 3, Flask 3.1.0, SQLite3, HTML/CSS/JS). Obecnie cała logika F01–F05 znajduje się w jednym pliku `app.py` oraz `init_db.py`, a widoki w `templates/w01_auth.html`–`w04_dyspozytor.html`.  
> **Zadanie:** Wydziel warstwę danych (`schema.sql`, `db.py`, `models/`), kontrolery jako Flask Blueprints (`controllers/kierowca.py`, `controllers/dyspozytor.py`) i cienki punkt startowy `app.py`.  
> **Ograniczenia:** Zachowaj wszystkie działające funkcje F01–F05, parametryzowane zapytania SQL (`?`), `PRAGMA foreign_keys = ON`, hashowanie haseł (`werkzeug.security`) oraz zgodność z dotychczasową komendą uruchomienia z `README.md`.  
> **Wynik:** Drzewo katalogów, pełny kod zmienionych plików i lista zmian w `templates/`.  
> **Sprawdzenie:** Po uruchomieniu `init_db.py` i `flask --app app run` strona `/w01` ładuje się bez błędów, a zapis zgłoszenia na `/w02` trafia do `roadfix.db` i przetrwa restart serwera.

**Zmiana w wyniku:** Zamiast ogólnego opisu wzorca MVC lub przepisania aplikacji od zera w inny sposób, model przygotował dokładny podział plików spójny z istniejącą bazą SQLite, zachował wszystkie reguły walidacji F01–F05 oraz wskazał konieczność aktualizacji nazw tras w `url_for` dla Blueprintów.

---

## 2. Uzupełnione szablony promptów (P1–P4) i rzeczywiste wyniki

### P1 – Plan MVP i mapa MVC
- **Data / czat:** 16.12.2026 / Gemini
- **Treść promptu:**
  > Pomóż nam zaplanować MVP 1.0 projektu **Roadfix**.  
  > **Cel użytkownika:** Kierowca w awarii szybko wzywa pomoc drogową z GPS/adresem i śledzi status, a dyspozytor obsługuje kolejkę wezwań i przydziela wolne lawety.  
  > **Stos:** Python 3, Flask 3.1.0, SQLite (`sqlite3`), HTML/CSS/JS.  
  > **Zakres:** F01 (rejestracja SMS, logowanie, reset hasła), F02 (lokalizacja GPS lub adres ręczny), F03 (dane pojazdu i wysłanie zgłoszenia bez duplikatów), F04 (panel dyspozytora, zmiana statusu, atomowe przypisanie lawety, pseudonimizacja po zamknięciu), F05 (podgląd statusu kierowcy z auto-odświeżaniem).  
  > **Widoki i dane:** W01–W04 oraz 4 tabele (`uzytkownik`, `dyspozytor`, `laweta`, `zgloszenie`) z `docs/roadmap-v1.md`.  
  > **Aktualny stan i pliki:** Monolityczny `app.py`, `init_db.py`, `templates/base.html`, `w01_auth.html`, `w02_wezwanie.html`, `w03_status.html`, `w04_dyspozytor.html`, `static/style.css`.  
  > Przygotuj plan wykorzystania istniejącego kodu z podziałem na Model, Widok i prosty Kontroler. Dla każdej funkcji wskaż pliki MVC oraz warunek poprawności. Wypisz braki i założenia. Wynik: mapa plików i kolejność małych zmian (na tym etapie tylko plan).
- **Rzeczywisty wynik:** Otrzymano mapę plików MVC (`db.py`, `schema.sql`, `models/uzytkownik.py`, `models/zgloszenie.py`, `controllers/kierowca.py`, `controllers/dyspozytor.py`, cienki `app.py`), tabelę przypisania funkcji F01–F05 do warstw M/V/C oraz plan 4 małych kroków pod commity. Zapisano zaakceptowany plan w `docs/architektura-mvc.md`.

---

### P2 – Szkielet i uporządkowanie kodu MVC
- **Data / czat:** 16.12.2026 / Gemini
- **Treść promptu:**
  > Wykonaj pierwszy etap zaakceptowanego planu z `docs/architektura-mvc.md` dla projektu **Roadfix**.  
  > **Technologie:** Python 3, Flask 3.1.0, SQLite3.  
  > **Aktualne pliki:** `app.py`, `init_db.py`, `templates/base.html` i szablony W01–W04.  
  > Wyodrębnij schemat bazy do `schema.sql`, połączenie i inicjalizację do `db.py`, logikę danych do `models/` oraz kontrolery jako Flask Blueprints w `controllers/` (`kierowca_bp`, `dyspozytor_bp`), pozostawiając w `app.py` wyłącznie utworzenie aplikacji i rejestrację Blueprintów. Zachowaj istniejące dane i działanie `init_db.py`. Przygotuj działającą ścieżkę od `/w01` przez kontroler i model do widoku.  
  > Zwróć drzewo katalogów, pełny kod zmienionych plików i polecenia uruchomienia dla Windows PowerShell.  
  > **Kryterium:** Aplikacja startuje przez `flask --app app run` i poprawnie wczytuje dane z modelu.
- **Rzeczywisty wynik:** Wygenerowano `schema.sql`, `db.py`, uproszczony `init_db.py`, `app.py` z rejestracją Blueprintów oraz pakiety `models/` i `controllers/`. Zaktualizowano odwołania `url_for` w `templates/base.html`, `w02_wezwanie.html`, `w03_status.html` i `w04_dyspozytor.html`.

---

### P3 – Funkcje MVP w architekturze MVC (z przykładami wejścia i wyniku)
- **Data / czat:** 16.12.2026 / Gemini
- **Zastosowanie iteracyjne:** Po wydzieleniu szkieletu P2 zweryfikowano i przeniesiono do osobnych funkcji modelu i kontrolera kolejno: **F01** (`models/uzytkownik.py` + `controllers/kierowca.py`), **F02+F03** (`utworz_zgloszenie` + `/w02`), **F04** (`zaktualizuj_zgloszenie` + `controllers/dyspozytor.py`) oraz **F05** (`pobierz_ostatnie_zgloszenie_z_laweta` + `/w03`).
- **Przykładowy pełny prompt P3 (dla kluczowej funkcji F04 – obsługa zgłoszenia i lawet):**
  > W aktualnym kodzie MVC (`db.py`, `models/zgloszenie.py`, `controllers/dyspozytor.py`, `templates/w04_dyspozytor.html`) wykonaj wyłącznie **F04 – obsługę zgłoszeń w panelu dyspozytora**.  
  > **Użytkownik:** Zalogowany dyspozytor (`session["dyspozytor_id"]`).  
  > **Dane wejściowe:** `zgloszenie_id`, `status`, `laweta_id` (opcjonalnie), `powod_odrzucenia`.  
  > **Reguły modelu (`zaktualizuj_zgloszenie`):**  
  > 1. Zakaz odrzucenia zgłoszenia ze statusu `Laweta w drodze`.  
  > 2. Status `Odrzucone` wymaga niepustego powodu odrzucenia.  
  > 3. Status `Laweta w drodze` wymaga wybranej dostępnej lawety.  
  > 4. Zajęcie lawety musi być atomowe (`UPDATE laweta SET czy_dostepna = 0 WHERE id = ? AND czy_dostepna = 1`), a jej zmiana, odpięcie lub zamknięcie zgłoszenia ma przywracać `czy_dostepna = 1`.  
  > 5. Zamknięcie (`Zakończone` / `Odrzucone`) zapisuje `data_zakonczenia` i zeruje (`NULL`) dane wrażliwe (`szerokosc_gps`, `dlugosc_gps`, `adres_reczny`, `nr_rejestracyjny_pojazdu`).  
  > **Kontroler:** Odbiera `POST /w04`, wywołuje `zaktualizuj_zgloszenie(...)`, przekazuje komunikat przez `flash` i przekierowuje na `dyspozytor.w04_dyspozytor`.  
  > **Przykład poprawny:** Status `Przyjęte`, laweta `NO 12345` -> zapis w `zgloszenie`, `czy_dostepna = 0` w `laweta`, komunikat „Zaktualizowano status zgłoszenia.”.  
  > **Przykład błędny:** Status `Odrzucone`, pusty `powod_odrzucenia` -> brak zmian w bazie, komunikat „Przy odrzuceniu zgłoszenia musisz podać powód.”.  
  > Używaj wyłącznie zapytań parametryzowanych i zachowaj F01–F03 oraz F05. Zwróć zmienione pliki i kroki sprawdzenia przypadku poprawnego, błędnego oraz trwałości po restarcie.
- **Przykłady wejścia/wyniku dla pozostałych funkcji ujęte w P3:**
  - **F01:** Poprawne: `+48600100200` / `haslo123` -> przekierowanie do W02/W03; błędne: złe hasło -> „Błędny numer telefonu lub hasło.” lub błędny kod SMS -> „Kod SMS jest nieprawidłowy.”.
  - **F02+F03:** Poprawne: GPS lub adres ręczny + marka, kolor, rejestracja -> zapis w `zgloszenie` i przekierowanie na W03; błędne: brak GPS i adresu -> „Uzupełnij lokalizację (GPS lub adres ręczny) oraz wszystkie dane pojazdu.” albo drugie aktywne zgłoszenie -> „Masz już jedno aktywne zgłoszenie.”.
  - **F05:** Poprawne: odczyt statusu i przypisanej lawety w W03; po zamknięciu ukrycie pól wyzerowanych wartością `NULL` oraz wyświetlenie powodu odrzucenia.
- **Rzeczywisty wynik:** Logika wszystkich 5 funkcji została całkowicie odseparowana od tras Flask i umieszczona w `models/uzytkownik.py` oraz `models/zgloszenie.py`. Kontrolery nie wykonują już żadnych bezpośrednich zapytań SQL.

---

### P4 – Diagnoza, poprawka i przegląd zgodności przed odbiorem v1.0.0
- **Data / czat:** 16.12.2026 / Gemini
- **Treść promptu:**
  > Sprawdź zgodność kodu MVC (`app.py`, `db.py`, `schema.sql`, `models/`, `controllers/`, `templates/`) z mapą MVP 1.0 (`docs/roadmap-v1.md`, `docs/architektura-mvc.md`).  
  > **Sposób uruchomienia i wersje narzędzi:** Windows PowerShell, Python 3, Flask 3.1.0, SQLite (`init_db.py` + `flask --app app run`).  
  > **Zgłoszona niezgodność / punkt przeglądu:**  
  > 1. Po przeniesieniu tras do Blueprintów (`kierowca`, `dyspozytor`) stare odwołania w szablonach (np. `url_for('w01_auth')`, `url_for('w04_login')`) powodują błąd `werkzeug.routing.exceptions.BuildError` przy otwieraniu stron.  
  > 2. Sprawdzenie, czy przy powrocie statusu aktywnego lub zmianie lawety w `zaktualizuj_zgloszenie` nie zostaje w bazie nieaktualny `powod_odrzucenia` ani zablokowana laweta.  
  > Ustal przyczynę i zaproponuj najmniejszą poprawkę zachowującą podział MVC. Odróżnij testy wykonane od proponowanych; potwierdzaj uruchomienie tylko wtedy, gdy rzeczywiście je wykonano.
- **Rzeczywisty wynik i wprowadzone poprawki:**
  1. **Naprawa `BuildError` w widokach:** We wszystkich odwołaniach `url_for` w `templates/base.html`, `w02_wezwanie.html`, `w03_status.html` i `w04_dyspozytor.html` dodano przedrostki Blueprintów (`kierowca.*` oraz `dyspozytor.*`).
  2. **Czyszczenie stanu w modelu `models/zgloszenie.py`:** Dodano walidację `if nowy_status not in STATUSY`, wywołanie `conn.rollback()` przy kolizji zajęcia lawety oraz jawne czyszczenie `powod_odrzucenia = NULL` przy zapisie statusów innych niż `Odrzucone`.
  3. **Ścieżka bazy niezależna od katalogu roboczego:** W `db.py` oparto `DB_PATH` i `SCHEMA_PATH` o `os.path.dirname(os.path.abspath(__file__))`, dzięki czemu aplikacja zawsze korzysta z właściwego pliku `roadfix.db` i `schema.sql`.
  4. **Rozróżnienie testów:** Pełną listę testów wykonanych i wymagających ostatecznego przeklikania po refaktoryzacji MVC ujęto w `docs/testy-v1.0.md`.
