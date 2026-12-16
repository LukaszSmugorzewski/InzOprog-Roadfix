# Testy odbiorcze MVP v1.0 (architektura MVC) – Roadfix

**Wersja:** v1.0.0 (MVC)  
**Data testów:** 16.12.2026  
**Środowisko:** Windows (PowerShell), Python 3, Flask 3.1.0, SQLite (`roadfix.db`), adres `http://127.0.0.1:5000`.  
**Zasada raportowania:** Status `działa` wpisujemy wyłącznie po rzeczywistym wykonaniu scenariusza w działającej wersji MVC.

---

## 1. Testy funkcjonalne (przypadek poprawny i błędny dla F01–F05)

| ID | Funkcja | Typ | Scenariusz i dane wejściowe | Oczekiwany wynik | Rzeczywisty wynik | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **T01** | Start MVC | Poprawny | Uruchomienie `init_db.py` i `flask --app app run`; otwarcie `/`, `/w01`, `/w04`. | Brak błędów importu i `BuildError`; utworzenie/odczyt `roadfix.db` przez `db.py` i `schema.sql`; strona `/w01` zwraca HTTP 200. | *Uzupełnij po uruchomieniu MVC.* | **niewykonany** |
| **T02** | **F01** | Poprawny | Logowanie kierowcy (`+48600100200` / `haslo123`) oraz rejestracja nowego numeru (np. `+48600999888`) z potwierdzeniem lokalnego 4-cyfrowego kodu SMS. | Poprawne logowanie i przekierowanie do W02 (lub W03); nowe konto zapisuje się w tabeli `uzytkownik` z hashem hasła. | *Uzupełnij po uruchomieniu MVC.* | **niewykonany** |
| **T03** | **F01** | Błędny | Próba logowania ze złym hasłem; próba rejestracji na istniejący numer `+48600100200`; wpisanie błędnego kodu SMS przy rejestracji/resecie. | Brak zalogowania/zapisu; wyświetlenie odpowiedniego komunikatu błędu (`Błędny numer telefonu lub hasło.` / `Konto na ten numer telefonu już istnieje.` / `Kod SMS jest nieprawidłowy.`). | *Uzupełnij po uruchomieniu MVC.* | **niewykonany** |
| **T04** | **F02** | Poprawny | W W02 pobranie współrzędnych GPS lub wpisanie adresu ręcznego (np. `Olsztyn, ul. Warszawska 10`) wraz z danymi pojazdu. | Formularz przechodzi walidację w `models/zgloszenie.py` i zapisuje lokalizację w `zgloszenie`. | *Uzupełnij po uruchomieniu MVC.* | **niewykonany** |
| **T05** | **F02** | Błędny | Wysłanie formularza W02 bez współrzędnych GPS i z pustym polem adresu ręcznego (lub z niepoprawnym tekstem w polu GPS). | Zapis zablokowany przez model; komunikat `Uzupełnij lokalizację (GPS lub adres ręczny) oraz wszystkie dane pojazdu.` lub `Niepoprawny format współrzędnych GPS.`. | *Uzupełnij po uruchomieniu MVC.* | **niewykonany** |
| **T06** | **F03** | Poprawny | Wysłanie kompletnego zgłoszenia w W02 (lokalizacja + marka, kolor, nr rejestracyjny) bez innego aktywnego zgłoszenia. | Zapis nowego rekordu ze statusem `Oczekujące na dyspozytora` i automatyczne przekierowanie na W03. | *Uzupełnij po uruchomieniu MVC.* | **niewykonany** |
| **T07** | **F03** | Błędny | (a) Wysłanie W02 bez numeru rejestracyjnego/marki/koloru; (b) próba utworzenia drugiego zgłoszenia przez wejście na `/w02` przy aktywnym zgłoszeniu. | (a) Błąd walidacji bez zapisu; (b) blokada duplikatu i informacja z przekierowaniem do aktywnego zgłoszenia w W03. | *Uzupełnij po uruchomieniu MVC.* | **niewykonany** |
| **T08** | **F04** | Poprawny | Logowanie dyspozytora (`dyspozytor1` / `admin123`), zmiana statusu na `Przyjęte`, następnie `Laweta w drodze` z przypisaniem `NO 12345`, potem zmiana na `Zakończone`. | Laweta `NO 12345` znika z listy dostępnych dla innych zgłoszeń na czas obsługi, a po `Zakończone` wraca jako dostępna (`czy_dostepna = 1`); zgłoszenie znika z listy aktywnych w W04. | *Uzupełnij po uruchomieniu MVC.* | **niewykonany** |
| **T09** | **F04** | Błędny | (a) Próba ustawienia `Odrzucone` bez powodu; (b) próba ustawienia `Laweta w drodze` bez wybranej lawety; (c) próba odrzucenia zgłoszenia ze statusu `Laweta w drodze`. | W każdym przypadku model odrzuca zmianę, baza pozostaje nietknięta, a W04 wyświetla czerwony komunikat walidacyjny. | *Uzupełnij po uruchomieniu MVC.* | **niewykonany** |
| **T10** | **F05** | Poprawny | Sprawdzenie widoku W03 w trakcie obsługi oraz po zamknięciu/odrzuceniu zgłoszenia przez dyspozytora. | W trakcie: widoczny status, lokalizacja i przypisana laweta. Po zamknięciu/odrzuceniu: brak GPS, adresu i numeru rejestracyjnego (`NULL` w bazie), komunikat o usunięciu danych wrażliwych, powód odrzucenia i przycisk `Utwórz nowe zgłoszenie (W02)`. | *Uzupełnij po uruchomieniu MVC.* | **niewykonany** |
| **T11** | **F05** | Błędny | (a) Próba wejścia na `/w03` bez zalogowania; (b) odświeżenie W03 przy zatrzymanym serwerze Flask. | (a) Przekierowanie na `/w01` z komunikatem błędu; (b) wyświetlenie paska `Brak połączenia z serwerem. Sprawdź internet i spróbuj ponownie.` bez utraty ostatniego widoku. | *Uzupełnij po uruchomieniu MVC.* | **niewykonany** |
| **T12** | Trwałość danych | Poprawny | Zatrzymanie serwera (`Ctrl+C`), ponowne uruchomienie `flask --app app run`, zalogowanie na nowo założone konto z T02 i wejście w W03. | Konto z T02 oraz ostatnie zgłoszenia zapisane przed restartem nadal znajdują się w `roadfix.db`. | *Uzupełnij po uruchomieniu MVC.* | **niewykonany** |

---

## 2. Weryfikacja uruchomienia u obu członków zespołu (według `README.md`)

| Osoba | System / środowisko | Instalacja i start z `README.md` | Pełny proces W01 → W04 → W03 | Status |
| :--- | :--- | :--- | :--- | :--- |
| **Łukasz Smugorzewski** | Windows PowerShell, Python 3, Flask 3.1.0 | *Potwierdzić po pobraniu finalnego stanu MVC* | *Potwierdzić po przejściu T01–T12* | **niewykonany** |
| **Wojciech Żyra** | Windows PowerShell, Python 3, Flask 3.1.0 | *Potwierdzić po `git pull` i uruchomieniu z `README.md`* | *Potwierdzić po przejściu głównego procesu* | **niewykonany** |
