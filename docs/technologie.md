# Technologie i narzędzia – Roadfix v1

## Wykorzystywany czat AI
- Łukasz: Gemini (plan bezpłatny)
- Wojciech: [wpisz nazwę czatu używanego przez Wojtka]

## Zestaw technologii i role składników

| Obszar | Wybór | Rola w projekcie |
| :--- | :--- | :--- |
| **Widoki (Frontend)** | React (HTML, CSS, JavaScript) | Interfejs użytkownika: responsywne ekrany mobilne kierowcy (W01–W03) oraz webowy panel dyspozytora (W04), obsługa formularzy i komunikatów. |
| **Serwer (Backend)** | Node.js + Express | Obsługa żądań API, walidacja danych po stronie serwera, reguły przejść statusów, atomowe przypisywanie lawet i pseudonimizacja po zamknięciu zgłoszenia. |
| **Dane (Baza danych)** | SQLite | Trwały zapis tabel (`Użytkownik`, `Dyspozytor`, `Laweta`, `Zgłoszenie`) w lokalnym pliku bazy z obsługą kluczy obcych (FK). |
| **Praca zespołu i testy** | Visual Studio Code, Git, GitHub, DB Browser for SQLite, Postman | Edycja kodu, kontrola wersji, podgląd rekordów w bazie i ręczne testowanie endpointów API. |

## Uzasadnienie wyboru
W wersji MVP (v1) projektu Roadfix zdecydowaliśmy się na zestaw oparty na języku JavaScript (React + Node.js/Express) oraz bazie SQLite, stawiając na prostotę uruchomienia i szybkość wdrożenia. Zrezygnowaliśmy z natywnych rozwiązań mobilnych (np. React Native) oraz zewnętrznych serwerów baz danych (np. PostgreSQL), aby uniknąć czasochłonnej konfiguracji emulatorów i środowisk na dwóch komputerach. React pozwala zbudować jeden responsywny interfejs działający w przeglądarce zarówno w widoku mobilnym (ekrany kierowcy W01–W03), jak i na komputerze (panel dyspozytora W04). Zastosowanie Node.js na backendzie ujednolica język programowania między warstwą widoków a serwerem, co ułatwia podział prac i wzajemny przegląd kodu w zespole. Baza danych SQLite zapisuje wszystkie tabele w jednym lokalnym pliku bez konieczności instalowania osobnego serwera bazodanowego, a jednocześnie wspiera relacje i kontrolę kluczy obcych. Cały zestaw jest w pełni bezpłatny, uruchamia się lokalnie na komputerze każdej osoby z zespołu i w pełni pokrywa zakres MVP (F01–F05).

## Narzędzia i wersje
- **Node.js:** v[wpisz wersję, np. 22.x] (sprawdź: `node -v`)
- **npm:** v[wpisz wersję, np. 10.x] (sprawdź: `npm -v`)
- **Git:** v[wpisz wersję] (sprawdź: `git --version`)
- **Visual Studio Code:** aktualna wersja stabilna
- **DB Browser for SQLite:** narzędzie pomocnicze do podglądu pliku bazy `.sqlite`
- **Postman:** narzędzie pomocnicze do testowania zapytań API
