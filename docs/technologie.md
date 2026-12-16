# Technologie i narzędzia – Roadfix v1

## Wykorzystywany czat AI
- Łukasz: Gemini (wariant bezpłatny)
- Wojciech: [wpisz nazwę czatu AI Wojtka]

## Zestaw technologii i role składników

| Obszar | Wybór | Rola w projekcie |
| :--- | :--- | :--- |
| **Widoki** | HTML, CSS, JavaScript | Responsywny interfejs mobilny dla kierowcy (W01–W03) oraz webowy panel dyspozytora (W04), obsługa formularzy, GPS i odświeżania statusu. |
| **Serwer** | Python 3 + Flask | Obsługa żądań HTTP, walidacja danych, reguły przejść statusów, atomowe przypisywanie lawet i pseudonimizacja po zamknięciu zgłoszenia. |
| **Dane** | SQLite (moduł `sqlite3`) | Trwały zapis tabel (`Użytkownik`, `Dyspozytor`, `Laweta`, `Zgłoszenie`) w lokalnym pliku bazy z kontrolą kluczy obcych (FK). |
| **Praca zespołu** | Visual Studio Code, Git, GitHub | Edycja kodu, kontrola wersji, podział zadań i historia commitów. |

## Uzasadnienie wyboru
W wersji MVP (v1) projektu Roadfix zdecydowaliśmy się na zestaw Python 3 + Flask, HTML/CSS/JavaScript oraz bazę SQLite, stawiając na prostotę uruchomienia i stabilną pracę lokalną. Wybór jednego lekkiego serwera we Flasku pozwala szybko połączyć widoki, logikę walidacji, przejścia statusów oraz zapis w bazie bez rozbudowanej konfiguracji. Na potrzeby lokalnego prototypu v1 ekrany kierowcy (W01–W03) realizujemy jako responsywny widok mobilny (mobile-first) w przeglądarce, a panel dyspozytora (W04) jako widok webowy, co pozwala uniknąć czasochłonnej konfiguracji emulatorów Androida/iOS. Wykorzystanie czystego HTML, CSS i JavaScriptu bez ciężkich frameworków frontendowych ułatwia nam zrozumienie i wspólny przegląd całego kodu. Baza SQLite (przez wbudowany moduł `sqlite3`) przechowuje tabele projektu w jednym lokalnym pliku bez konieczności instalowania osobnego serwera bazodanowego, a jednocześnie obsługuje klucze obce i transakcje. Cały zestaw jest bezpłatny, działa tak samo u obu członków zespołu i w pełni wystarcza do realizacji funkcji F01–F05.

## Narzędzia i wersje
- **Python:** [np. 3.12.x] (`py -3 --version` / `python3 --version`)
- **Flask:** [sprawdź po instalacji: `pip show flask` lub wpisz 3.x]
- **SQLite (wbudowane w Pythona):** moduł `sqlite3`
- **Git:** [np. 2.47.x] (`git --version`)
- **Visual Studio Code:** [np. 1.95.x] (`code --version`)
