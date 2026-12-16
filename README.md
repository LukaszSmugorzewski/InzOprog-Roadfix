# Roadfix – aplikacja mobilna dla kierowców do szybszego wzywania pomocy drogowej

## 1. Zespół
- **Łukasz Smugorzewski** (180638, IO2) – GitHub: [LukaszSmugorzewski](https://github.com/LukaszSmugorzewski)
- **Wojciech Żyra** (180652, IO2) – GitHub: [Wojciechzyra](https://github.com/Wojciechzyra)

## 2. Idea i problem
Projekt rozwiązuje problem stresującego i nieefektywnego procesu wzywania pomocy drogowej w przypadku awarii pojazdu. Z aplikacji będą korzystać kierowcy samochodów osobowych, którzy potrzebują wsparcia na drodze. System funkcjonuje jako zamknięte rozwiązanie dedykowane dla jednej firmy pomocy drogowej, łącząc aplikację kliencką z panelem dyspozytorskim.

Obecnie użytkownik w stresie musi szukać numerów i telefonicznie tłumaczyć swoją lokalizację. Dzięki naszemu rozwiązaniu aplikacja automatycznie pobierze współrzędne GPS zdarzenia (lub umożliwi ręczne wpisanie adresu w przypadku braku sygnału czy zgody na udostępnienie lokalizacji) i wyśle zgłoszenie do panelu dyspozytora. Zapewni to usprawnienie procesu zgłaszania i redukcję pomyłek komunikacyjnych. Użytkownik będzie spokojniejszy, mając wgląd w aktualizowany przez dyspozytora status wezwania.

> **Ważne:** Aplikacja służy wyłącznie do wzywania pomocy technicznej i nie zastępuje numerów alarmowych – w przypadku bezpośredniego zagrożenia życia lub zdrowia użytkownik powinien dzwonić pod numer **112**. Odpowiedni komunikat ostrzegawczy wyświetlany jest również bezpośrednio na ekranie formularza wezwania pomocy.

## 3. Użytkownicy i scenariusz

### Użytkownicy
- **Kierowcy samochodów osobowych** – zgłaszający awarię w aplikacji mobilnej.
- **Dyspozytorzy** – odbierający zgłoszenia poprzez dedykowany panel webowy Roadfix.
- **Kierowcy lawet** – tylko w ramach rozszerzenia systemu (v2), udostępniający swoją lokalizację z terminala w pojeździe.

### Scenariusz
Użytkownik rejestruje się w aplikacji, podając numer telefonu (unikalny login), e-mail (do korespondencji) oraz hasło, a następnie potwierdza numer jednorazowym kodem SMS (kod SMS służy również do ewentualnego odzyskiwania hasła, natomiast samo logowanie odbywa się numerem telefonu i hasłem). W momencie awarii kierowca loguje się i otwiera formularz „Wezwij pomoc”. System automatycznie pobiera współrzędne GPS (jeśli sygnał jest niedostępny lub użytkownik odmówi dostępu, wpisuje adres ręcznie; przy aktywnym GPS pole adresu może służyć jako dodatkowa wskazówka dojazdu). Użytkownik dopisuje dane pojazdu (marka, kolor, numer rejestracyjny) i wysyła zgłoszenie. Dodawanie zdjęć uszkodzeń (F06) jest funkcją planowaną dopiero na drugą iterację (v2) i nie wchodzi w zakres MVP.

Aby uniknąć spamu, użytkownik może mieć tylko jedno aktywne zgłoszenie naraz (blokada trwa aż do uzyskania przez zgłoszenie statusu „Zakończone” lub „Odrzucone”). Nowe zgłoszenie trafia do bazy ze statusem „Oczekujące na dyspozytora” i pojawia się w automatycznie odświeżanym panelu dyspozytora wraz z wyróżnieniem wizualnym i sygnałem powiadomienia. Dyspozytor akceptuje i przejmuje wezwanie (zmieniając status na „Przyjęte”), a następnie ręcznie (w ramach MVP odbywa się to bez konta kierowcy lawety i mapy) przypisuje dostępną lawetę, zmieniając status na „Laweta w drodze”. W przypadku chwilowego braku wolnego sprzętu dyspozytor może nadać status „Oczekujące na sprzęt” (kolejkowanie zgłoszenia). Przed wysłaniem lawety (np. gdy wezwanie wykracza poza obszar działania firmy) dyspozytor może odrzucić zgłoszenie („Odrzucone”), wpisując powód – kierowca zobaczy go w aplikacji wraz ze wskazówką kontaktu z ubezpieczycielem (Assistance) lub inną lokalną pomocą drogową.

Kierowca śledzi postęp w widoku statusu, który aktualizuje się automatycznie w tle oraz ręcznie po kliknięciu przycisku „Odśwież status”. Po potwierdzeniu wykonania usługi dyspozytor zamyka zgłoszenie jako „Zakończone”, co automatycznie zwalnia przypisaną lawetę w systemie. Dane wrażliwe (dokładna lokalizacja GPS, adres ręczny, numer rejestracyjny pojazdu) są dostępne dla zalogowanego dyspozytora wyłącznie podczas obsługi aktywnego zgłoszenia. Natychmiast po ustawieniu statusu „Zakończone” lub „Odrzucone” dane te są trwale usuwane (nadpisywane wartością pustą), a zgłoszenie znika z listy aktywnych w panelu dyspozytora oraz z podglądu szczegółów w aplikacji kierowcy. Spseudonimizowany rekord (zachowujący powiązanie z kontem użytkownika na potrzeby wyświetlenia wyniku i obsługi ewentualnych reklamacji, wraz z datami, statusem końcowym, marką i kolorem pojazdu oraz powodem odrzucenia) jest przechowywany przez 12 miesięcy, po czym ulega trwałemu usunięciu. W ramach planowanego rozszerzenia (v2) użytkownik będzie mógł także dodawać zdjęcia awarii, śledzić pozycję przypisanej lawety na mapie oraz opłacić usługę w aplikacji.

## 4. Zakres funkcjonalny

| ID | Opis funkcjonalności | Zakres |
| :--- | :--- | :--- |
| **F01** | Użytkownik może zarejestrować konto (z weryfikacją numeru telefonu kodem SMS) oraz zalogować się przy użyciu numeru telefonu i hasła (e-mail służy do korespondencji). | MVP (v1) |
| **F02** | Użytkownik może udostępnić lokalizację zdarzenia poprzez automatyczny odczyt współrzędnych GPS lub ręczne wpisanie adresu (albo uzupełnić adres jako dodatkową wskazówkę przy GPS). | MVP (v1) |
| **F03** | Użytkownik może podać podstawowe dane swojego pojazdu (marka, kolor, numer rejestracyjny) i wysłać pojedyncze aktywne zgłoszenie. | MVP (v1) |
| **F04** | Dyspozytor (korzystając z wewnętrznego panelu webowego) odbiera powiadomienia o zgłoszeniach, przypisuje dostępną lawetę i zarządza statusem: Oczekujące na dyspozytora, Przyjęte, Oczekujące na sprzęt, Laweta w drodze, Zakończone, Odrzucone (wraz z podaniem powodu). | MVP (v1) |
| **F05** | Użytkownik może sprawdzić zaktualizowany status swojego pojedynczego, bieżącego zgłoszenia (automatycznie oraz ręcznie) i odczytać komunikaty od dyspozytora. | MVP (v1) |
| **F06** | Użytkownik może dodać opcjonalne zdjęcie uszkodzonego pojazdu lub sytuacji na drodze, co ułatwi dyspozytorowi dobór sprzętu. | Rozszerzenie (v2) |
| **F07** | Użytkownik może śledzić na wbudowanej mapie dokładne położenie jadącej do niego lawety, bazujące na danych o lokalizacji przesyłanych z osobnego urządzenia/modułu GPS kierowcy lawety. | Rozszerzenie (v2) |
| **F08** | Użytkownik może podpiąć kartę płatniczą i opłacić usługę bezpośrednio w aplikacji po jej zrealizowaniu. | Rozszerzenie (v2) |

## 5. Poza zakresem
- Wbudowany czat tekstowy na żywo i połączenia głosowe (VoIP) bezpośrednio w aplikacji między użytkownikiem a kierowcą lawety.
- Tryb offline: funkcja pozwalająca na wysłanie zgłoszenia wraz z koordynatami GPS za pomocą zakodowanej wiadomości SMS w przypadku całkowitego braku zasięgu internetu na trasie.

## 6. Organizacja współpracy
- **Wstępny podział zadań:** Łukasz zajmie się projektowaniem interfejsu (aplikacja mobilna) oraz funkcjonalnościami MVP; Wojciech odpowiedzialny będzie za bazę danych, architekturę panelu dyspozytora oraz dokumentację.
- **Komunikacja:** aplikacja Discord i spotkania na uczelni.
- **Aktualizacja ustaleń:** plik `README.md` na GitHubie.

## 7. Odnośniki
- **GitHub:** [InzOprog-Roadfix](https://github.com/LukaszSmugorzewski/InzOprog-Roadfix)
- **LaboChat:** [roadfix.labochat.com](https://roadfix.labochat.com/)
- **Road Map v1:** [docs/roadmap-v1.md](docs/roadmap-v1.md)
- **Technologie i narzędzia:** [docs/technologie.md](docs/technologie.md)
- **Prompty i testy (Lab 03):** [docs/prompty-v1.md](docs/prompty-v1.md), [docs/testy-v1.md](docs/testy-v1.md)
- **Architektura MVC (v1.0):** [docs/architektura-mvc.md](docs/architektura-mvc.md)
- **Prompty MVC (v1.0):** [docs/prompty-mvc-v1.0.md](docs/prompty-mvc-v1.0.md)
- **Testy MVP (v1.0):** [docs/testy-v1.0.md](docs/testy-v1.0.md)

## 8. Uruchomienie lokalne i inicjalizacja bazy (MVP v1.0 – MVC)

### Struktura MVC (skrót)
- **Model:** `db.py`, `schema.sql`, `models/uzytkownik.py`, `models/zgloszenie.py`
- **Widok:** `templates/` (`base.html`, `w01_auth.html`, `w02_wezwanie.html`, `w03_status.html`, `w04_dyspozytor.html`), `static/style.css`
- **Kontroler:** `app.py` (punkt startowy) oraz Blueprinty w `controllers/kierowca.py` i `controllers/dyspozytor.py`

Szczegółowa mapa odpowiedzialności znajduje się w [docs/architektura-mvc.md](docs/architektura-mvc.md).

### Wymagania
- Python 3 (z modułem `venv` i wbudowanym `sqlite3`)
- Git

### Instalacja i start – Windows (PowerShell)
```powershell
git clone [https://github.com/LukaszSmugorzewski/InzOprog-Roadfix.git](https://github.com/LukaszSmugorzewski/InzOprog-Roadfix.git)
cd InzOprog-Roadfix
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe init_db.py
.\.venv\Scripts\python.exe -m flask --app app run
