# Plan sprawdzenia i wyniki testów – Roadfix v1

**Data testów:** 16.12.2026  
**Środowisko testowe:** Windows (PowerShell), Python 3, Flask 3.1.0, SQLite (`roadfix.db`), przeglądarka Brave (`http://127.0.0.1:5000`).

## 1. Ocena spójności kodu z `docs/roadmap-v1.md` (przegląd statyczny)
- **Zrealizowany zakres:** Wszystkie 4 widoki (W01–W04), 4 tabele z kluczami PK/FK (`PRAGMA foreign_keys = ON`) oraz wszystkie 5 funkcji MVP (F01–F05) są zaimplementowane w `app.py`, `init_db.py` i `templates/`.
- **Zgodność zabezpieczeń:** Wszystkie zapytania SQL są parametryzowane (`?`), hasła są hashowane (`werkzeug.security`), przypisanie lawety odbywa się warunkowym zapytaniem atomowym (`WHERE id = ? AND czy_dostepna = 1`), a zamknięcie zgłoszenia czyści dane wrażliwe wartością `NULL`.
- **Znane ograniczenia wersji lokalnej v1 (zgodnie z założeniami Lab 03):**
  - Kod weryfikacyjny SMS nie jest wysyłany przez płatną bramkę GSM, lecz wyświetlany lokalnie w komunikacie na ekranie oraz w logach terminala.
  - Panel W04 sygnalizuje nowe zgłoszenia wizualnie (znacznik `NOWE` + auto-odświeżanie co 8 s) bez opcjonalnego sygnału dźwiękowego.
  - Automatyczne kasowanie spseudonimizowanych rekordów starszych niż 12 miesięcy przewidziane jest jako zadanie cykliczne w środowisku produkcyjnym (poza prostym serwerem lokalnym).

## 2. Scenariusze testów manualnych w działającej aplikacji

| ID | Funkcja | Scenariusz i dane wejściowe | Oczekiwany wynik | Rzeczywisty wynik | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **T01** | Inicjalizacja | Uruchomienie `init_db.py` i start serwera `flask --app app run`. | Utworzenie pliku `roadfix.db`, tabel, kont demo i 2 lawet; serwer dostępny pod `127.0.0.1:5000`. | Baza zainicjalizowana, strona `/w01` i `/static/style.css` zwracają kod 200. | **działa** |
| **T02** | F01 | Logowanie kierowcy na konto demo (`+48600100200` / `haslo123`) w W01. | Przekierowanie do W02 (lub W03 przy aktywnym zgłoszeniu). | Zalogowano poprawnie, przejście do formularza wezwania W02. | **działa** |
| **T03** | F01 | Rejestracja nowego numeru telefonu z potwierdzeniem lokalnego 4-cyfrowego kodu SMS. | Zapis nowego zweryfikowanego konta w `uzytkownik` i zalogowanie do W02. | *Do szybkiego sprawdzenia przed commitem (zmień na „działa” po kliknięciu).* | **niewykonany** |
| **T04** | F01 | Próba logowania z błędnym hasłem lub reset hasła kodem SMS. | Komunikat błędu przy złym haśle; zmiana hasła po podaniu poprawnego kodu SMS. | *Do szybkiego sprawdzenia przed commitem (zmień na „działa” po kliknięciu).* | **niewykonany** |
| **T05** | F02, F03 | Wysłanie zgłoszenia #1 w W02 z pobranym GPS (`53.73865, 20.501`), wskazówką (`olsztyn`) oraz danymi pojazdu (`skoda octavia, srebrna, nsz2137`). | Widoczny baner **112**; zapis zgłoszenia ze statusem `Oczekujące na dyspozytora` i przejście do W03. | Zgłoszenie #1 zapisane z GPS, adresem i danymi auta; przekierowanie do W03. | **działa** |
| **T06** | F03 | Próba ponownego wejścia do W02 przy aktywnym zgłoszeniu. | Informacja o istniejącym aktywnym zgłoszeniu i blokada utworzenia duplikatu. | Wyświetlony komunikat z linkiem do bieżącego zgłoszenia w W03. | **działa** |
| **T07** | F04, F05 | Logowanie dyspozytora (`dyspozytor1` / `admin123`) w W04, odbiór zgłoszenia #1 ze znacznikiem `NOWE`, zmiana statusu na `Przyjęte` i przypisanie lawety `NO 12345`. | Zapis w bazie; w W03 u kierowcy widać status `Przyjęte` i przypisaną lawetę `NO 12345 (Laweta standardowa (do 3.5t))`. | Status oraz przypisana laweta natychmiast widoczne po stronie kierowcy w W03. | **działa** |
| **T08** | F04 | Próba odrzucenia zgłoszenia będącego w statusie `Laweta w drodze` albo odrzucenia bez wpisania powodu. | Blokada zapisu i czerwony komunikat walidacyjny w W04. | *Do szybkiego sprawdzenia przed commitem (zmień na „działa” po kliknięciu).* | **niewykonany** |
| **T09** | F04, F05 | Utworzenie zgłoszenia #2 (`takie tam auto, biale`) i jego odrzucenie przez dyspozytora z podaniem powodu. | Zgłoszenie znika z W04; w W03 znikają GPS, adres i nr rejestracyjny, pojawia się komunikat o usunięciu danych wrażliwych, powód odrzucenia, wskazówka o Assistance oraz przycisk `Utwórz nowe zgłoszenie (W02)`. | Wszystkie elementy (status `Odrzucone`, brak numeru rejestracyjnego i lokalizacji, komunikat o pseudonimizacji, powód odrzucenia, przycisk W02) działają zgodnie z planem. | **działa** |
| **T10** | Trwałość danych | Zatrzymanie serwera (`Ctrl+C`), ponowny start `flask --app app run` i odświeżenie W03. | Zapisane wcześniej zgłoszenie #2 i stan bazy SQLite są nadal dostępne po restarcie. | Po restarcie serwera dane z `roadfix.db` pozostały nienaruszone i nadal wyświetlają się w W03. | **działa** |

## 3. Wykryte i naprawione błędy przed testami końcowymi
- **Błąd 1:** Plik `templates/w03_status.html` zawierał kod panelu dyspozytora W04, a `w04_dyspozytor.html` odwoływał się do nieistniejącej kolumny `l.opis`. **Poprawka:** Zamieniono zawartość szablonu W04 i utworzono właściwy `templates/w03_status.html`.
- **Błąd 2:** Odpięcie lawety na `-- brak --` w panelu W04 nie zwalniało pola `czy_dostepna`. **Poprawka:** Uzupełniono logikę aktualizacji tabeli `laweta` w `app.py`.
