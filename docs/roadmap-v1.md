### 1. Cel i granice wersji v1

- Tytuł projektu: Roadfix – aplikacja mobilna dla kierowców do szybszego wzywania pomocy drogowej.
- Główny odbiorca: Kierowcy samochodów osobowych potrzebujący pomocy technicznej na drodze oraz dyspozytorzy firmy pomocy drogowej.
- Główny cel v1: Umożliwienie kierowcy szybkiego wysłania zgłoszenia awarii z lokalizacją i danymi auta oraz zapewnienie dyspozytorowi możliwości jego obsługi.

**Efekt dla użytkownika w v1:**
W pierwszej wersji kierowca zakłada konto przypisane do numeru telefonu i w razie awarii wysyła zgłoszenie kilkoma kliknięciami, bez konieczności szukania numeru do pomocy drogowej. System pobiera jego lokalizację GPS lub pozwala wpisać adres ręcznie (albo dodać go jako wskazówkę do GPS), a także zbiera podstawowe dane pojazdu ułatwiające identyfikację. Dyspozytor natychmiast widzi nowe zgłoszenie w automatycznie odświeżanym panelu webowym i zmienia jego status np. na Przyjęte lub Laweta w drodze. Dzięki temu kierowca ma pewność, że pomoc została wezwana i zna bieżący etap realizacji swojego zgłoszenia.

- Wybrane funkcje MVP (v1): F01, F02, F03, F04, F05.
- Odłożone do kolejnych iteracji (v2+):
  - F06 (dodawanie zdjęć zdarzenia),
  - F07 (śledzenie lawety na mapie),
  - F08 (płatności kartą w aplikacji).

### 2. Widoki wstęp

| Widok | Potrzebne dane | Funkcjonalność |
| :--- | :--- | :--- |
| **W01 Logowanie i rejestracja** | Użytkownik | F01 Rejestracja (weryfikacja SMS) i logowanie numerem telefonu oraz hasłem. |
| **W02 Formularz wezwania pomocy** | Użytkownik, Zgłoszenie | F02 Podanie lokalizacji (GPS i/lub ręcznie), F03 Wysłanie danych pojazdu. |
| **W03 Status aktywnego zgłoszenia** | Zgłoszenie | F05 Podgląd aktualnego statusu (auto + ręczne odświeżanie) i komunikatów. |
| **W04 Panel dyspozytora** | Użytkownik, Dyspozytor, Zgłoszenie, Laweta | F04 Odbiór zgłoszenia, przypisanie dostępnej lawety i zmiana statusu. |

### 3. Widoki

**W01 – Ekran logowania i rejestracji**
- Kto korzysta i po co: Kierowca – żeby założyć konto na swój numer telefonu (z jednorazową weryfikacją SMS), zalogować się numerem i hasłem albo zresetować zapomniane hasło kodem SMS.
- Dane wprowadzane: Przy rejestracji: numer telefonu (login), e-mail (do kontaktu), hasło oraz jednorazowy kod weryfikacyjny SMS; przy logowaniu: numer telefonu i hasło; przy resecie hasła: numer telefonu, kod SMS i nowe hasło.
- Dane wyświetlane: Logo Roadfix, przełącznik „Logowanie / Rejestracja”, link „Nie pamiętam hasła”, pola formularza i przycisk zatwierdzający.
- Po poprawnym działaniu: Aplikacja przenosi kierowcę do formularza zgłoszenia (W02) albo od razu do ekranu statusu (W03), jeśli ma już aktywne wezwanie.
- Po błędzie: Wyświetla się czerwony komunikat pod formularzem, np. „Błędny numer telefonu lub hasło”, „Kod SMS jest nieprawidłowy” albo „Konto na ten numer już istnieje”.

**W02 – Formularz wezwania pomocy**
- Kto korzysta i po co: Kierowca – żeby szybko podać, gdzie stoi i jakim autem jedzie, a potem wysłać zgłoszenie do firmy.
- Dane wprowadzane: Lokalizacja (współrzędne pobierane automatycznie z GPS i/lub wpisywany ręcznie adres albo dodatkowa wskazówka dojazdu), marka auta, kolor, numer rejestracyjny.
- Dane wyświetlane: Nagłówek z przyciskiem „Wyloguj”, widoczny baner ostrzegawczy „W sytuacji zagrożenia życia lub zdrowia zadzwoń pod numer alarmowy 112”, status pobrania GPS (np. „Pobrano współrzędne”), pole tekstowe na ręczny adres lub wskazówkę, pola na dane pojazdu i przycisk „Wezwij pomoc”.
- Po poprawnym działaniu: Zgłoszenie zapisuje się w bazie ze statusem „Oczekujące na dyspozytora”, a ekran automatycznie przełącza się na widok statusu (W03).
- Po błędzie:
  - Brak zgody na GPS lub brak sygnału – komunikat „Nie udało się pobrać GPS, wpisz adres ręcznie” i oznaczenie pola adresu jako wymaganego.
  - Puste pola auta lub brak zarówno GPS, jak i adresu ręcznego – komunikat „Uzupełnij lokalizację oraz wszystkie dane pojazdu”.
  - Próba wysłania kolejnego zgłoszenia – komunikat „Masz już jedno aktywne zgłoszenie”.

**W03 – Status aktywnego zgłoszenia**
- Kto korzysta i po co: Kierowca – żeby na bieżąco sprawdzać, na jakim etapie jest jego wezwanie i czy laweta już wyjechała.
- Dane wprowadzane: Brak (widok odświeża się automatycznie co 10–15 sekund oraz ręcznie po kliknięciu przycisku „Odśwież status”).
- Dane wyświetlane: Aktualny status zgłoszenia („Oczekujące na dyspozytora”, „Przyjęte”, „Oczekujące na sprzęt”, „Laweta w drodze”, „Zakończone”, „Odrzucone”), podsumowanie podanych danych auta i lokalizacji (dla aktywnego zgłoszenia), ewentualny komunikat od dyspozytora (w tym powód odrzucenia wraz ze wskazówką kontaktu z ubezpieczycielem Assistance lub inną lokalną pomocą drogową) oraz przycisk „Odśwież status”.
- Po poprawnym działaniu: Ekran automatycznie pobiera zmiany statusu z bazy lub aktualizuje je natychmiast po kliknięciu „Odśwież status”. Gdy status zmieni się na „Zakończone” lub „Odrzucone”, pola lokalizacji oraz numeru rejestracyjnego znikają z podsumowania (zastępuje je komunikat „Dane wrażliwe zostały usunięte po zakończeniu obsługi”), a kierowca nadal widzi status końcowy, markę i kolor auta oraz ewentualny powód odrzucenia (pobierane ze spseudonimizowanego rekordu w tabeli `Zgłoszenie` po zalogowanym `uzytkownik_id`) wraz z przyciskiem powrotu do nowego zgłoszenia (W02).
- Po błędzie: Brak zasięgu/internetu – aplikacja zachowuje ostatni pobrany stan i wyświetla komunikat „Brak połączenia z serwerem. Sprawdź internet i spróbuj ponownie”.

**W04 – Panel dyspozytora (widok webowy)**
- Kto korzysta i po co: Dyspozytor – żeby odbierać nowe wezwania od kierowców, przypisywać dostępną lawetę i zmieniać statusy obsługi.
- Dane wprowadzane: Wybór nowego statusu z listy, wybór dostępnej lawety z listy oraz obowiązkowy powód w przypadku odrzucenia zgłoszenia.
- Dane wyświetlane: Pasek górny z przyciskiem „Wyloguj”, automatycznie odświeżana (co 5–10 sekund) tabela aktywnych zgłoszeń z wizualnym oznaczeniem nowych wezwań („NOWE”) i opcjonalnym sygnałem dźwiękowym (numer telefonu kierowcy, współrzędne GPS i/lub ręczny adres, dane auta, aktualny status) oraz przyciski zapisu zmian przy każdym wierszu.
- Po poprawnym działaniu: Zmiana zapisuje się w bazie i pojawia się komunikat „Zaktualizowano status zgłoszenia”. Po ustawieniu „Zakończone” lub „Odrzucone” zgłoszenie znika z listy aktywnych w W04, a dane wrażliwe zostają w bazie spseudonimizowane.
- Po błędzie: Próba ustawienia statusu „Odrzucone” bez wpisania powodu lub próba przypisania lawety zajętej chwilę wcześniej przez innego dyspozytora blokuje zapis i wyświetla komunikat walidacyjny.

### 4. Struktura bazy danych

| Tabela | Podstawowe pola |
| :--- | :--- |
| **Użytkownik** | `id` (PK, liczba), `numer_telefonu` (tekst, unikalny), `email` (tekst), `haslo_hash` (tekst), `czy_zweryfikowany` (wartość logiczna), `data_utworzenia` (data i godzina) |
| **Dyspozytor** | `id` (PK, liczba), `login` (tekst, unikalny), `haslo_hash` (tekst), `imie_nazwisko` (tekst) |
| **Laweta** | `id` (PK, liczba), `nr_rejestracyjny` (tekst, unikalny), `opis_pojazdu` (tekst), `czy_dostepna` (wartość logiczna) |
| **Zgłoszenie** | `id` (PK, liczba), `uzytkownik_id` (FK, liczba), `dyspozytor_id` (FK, liczba – opcjonalny), `laweta_id` (FK, liczba – opcjonalny), `szerokosc_gps` (liczba – opcjonalna), `dlugosc_gps` (liczba – opcjonalna), `adres_reczny` (tekst – opcjonalny), `marka_pojazdu` (tekst), `kolor_pojazdu` (tekst), `nr_rejestracyjny_pojazdu` (tekst – czyszczony po zamknięciu), `status` (tekst), `powod_odrzucenia` (tekst – opcjonalny), `data_utworzenia` (data i godzina), `data_zakonczenia` (data i godzina – opcjonalna) |

**Relacje i krotności:**
- `Użytkownik` -> `Zgłoszenie` (1:N) – jeden kierowca może mieć w historii wiele zgłoszeń, ale maksymalnie jedno aktywne naraz.
- `Dyspozytor` -> `Zgłoszenie` (1:N) – jeden dyspozytor może obsługiwać wiele zgłoszeń.
- `Laweta` -> `Zgłoszenie` (1:N) – jedna laweta może być przypisana do wielu zgłoszeń w historii, ale tylko do jednego aktywnego w danym momencie.

**Zasady retencji i pseudonimizacji danych:**
- **Dostęp podczas obsługi:** dane wrażliwe aktywnego zgłoszenia (`szerokosc_gps`, `dlugosc_gps`, `adres_reczny`, `nr_rejestracyjny_pojazdu` oraz `numer_telefonu` pobierany z powiązanego rekordu w tabeli `Użytkownik`) są widoczne wyłącznie dla zalogowanego dyspozytora w panelu W04.
- **Natychmiastowe czyszczenie danych po zamknięciu (pseudonimizacja):** w chwili zmiany statusu na `Zakończone` lub `Odrzucone` system nadpisuje wartością `NULL` pola `szerokosc_gps`, `dlugosc_gps`, `adres_reczny` oraz `nr_rejestracyjny_pojazdu` w tabeli `Zgłoszenie` i ukrywa zgłoszenie w panelu W04. Pole `numer_telefonu` nie jest zapisywane w tabeli `Zgłoszenie` – pozostaje wyłącznie w koncie kierowcy (tabela `Użytkownik`) na potrzeby logowania i przestaje być widoczne dla dyspozytora wraz ze zniknięciem zgłoszenia z listy aktywnych. Klucz `uzytkownik_id` zostaje świadomie zachowany, aby umożliwić wyświetlenie wyniku zgłoszenia kierowcy w W03 oraz rozpatrywanie reklamacji.
- **Okres przechowywania historii:** spseudonimizowany rekord (`uzytkownik_id`, `data_utworzenia`, `data_zakonczenia`, `status`, `marka_pojazdu`, `kolor_pojazdu`, `powod_odrzucenia`) przechowywany jest przez **12 miesięcy** wyłącznie w celach statystycznych i reklamacyjnych, po czym jest trwale usuwany (lub wyzerowywany w polu `uzytkownik_id` w razie wcześniejszego usunięcia konta przez kierowcę). Ogólne pola `marka_pojazdu` i `kolor_pojazdu` (w odróżnieniu od `nr_rejestracyjny_pojazdu`) nie pozwalają na identyfikację osoby i celowo nie są traktowane jako dane usuwane przy pseudonimizacji.

### 5. Funkcjonalności MVP v1

**F01 – Rejestracja i logowanie użytkownika**
- Użytkownik: Kierowca samochodu osobowego.
- Powiązany widok: W01 (Ekran rejestracji i logowania).
- Potrzebne dane: `numer_telefonu`, `email`, `haslo_hash`, `czy_zweryfikowany` (tabela `Użytkownik`).
- Oczekiwane działanie: Przy rejestracji użytkownik w W01 podaje numer telefonu, adres e-mail oraz hasło, a następnie potwierdza numer jednorazowym kodem weryfikacyjnym SMS – system zapisuje rekord z `czy_zweryfikowany = true`. Kolejne logowania odbywają się przy użyciu numeru telefonu i hasła (kod SMS używany jest dodatkowo wyłącznie przy procedurze odzyskiwania zapomnianego hasła). Po zalogowaniu aplikacja przenosi użytkownika do W02 (lub W03, jeśli ma aktywne zgłoszenie).
- Warunek potwierdzający: Numer telefonu ma poprawny format, nie istnieje jeszcze w bazie przy rejestracji, a kod SMS lub hasło są poprawne.
- Sytuacja błędna / ograniczenie: Próba rejestracji na zajęty numer telefonu, błędne hasło lub nieprawidłowy kod SMS – system blokuje dostęp i wyświetla odpowiedni komunikat.

**F02 – Udostępnienie lokalizacji zdarzenia (GPS i/lub adres ręczny)**
- Użytkownik: Kierowca samochodu osobowego.
- Powiązany widok: W02 (Formularz wezwania pomocy).
- Potrzebne dane: `szerokosc_gps`, `dlugosc_gps`, `adres_reczny` (tabela `Zgłoszenie`).
- Oczekiwane działanie: Po uruchomieniu formularza w W02 aplikacja automatycznie pobiera współrzędne GPS z urządzenia. Jeśli sygnał jest niedostępny lub użytkownik odmówi dostępu do lokalizacji, wpisuje adres ręcznie. Gdy współrzędne GPS zostaną pobrane, użytkownik może dodatkowo wypełnić pole `adres_reczny` jako wskazówkę (np. numer zjazdu, kierunek jazdy). W bazie wszystkie trzy pola są technicznie opcjonalne, ale warstwa walidacji wymaga podania przynajmniej jednego kompletnego źródła lokalizacji.
- Warunek potwierdzający: Zgłoszenie zawiera jednocześnie poprawne `szerokosc_gps` i `dlugosc_gps` albo niepusty tekst w polu `adres_reczny`.
- Sytuacja błędna / ograniczenie: Brak współrzędnych GPS przy jednoczesnym pozostawieniu pustego pola `adres_reczny` – system blokuje wysłanie formularza i wymaga uzupełnienia lokalizacji.

**F03 – Podanie danych pojazdu i wysłanie zgłoszenia**
- Użytkownik: Kierowca samochodu osobowego.
- Powiązany widok: W02 (Formularz wezwania pomocy) oraz W03 (Ekran statusu zgłoszenia).
- Potrzebne dane: `uzytkownik_id`, `marka_pojazdu`, `kolor_pojazdu`, `nr_rejestracyjny_pojazdu`, `status`, `data_utworzenia` (tabela `Zgłoszenie`).
- Oczekiwane działanie: Użytkownik w W02 wpisuje markę, kolor oraz numer rejestracyjny auta i zatwierdza wezwanie. System zapisuje nowy rekord w tabeli `Zgłoszenie` ze statusem `Oczekujące na dyspozytora` i przekierowuje użytkownika do W03.
- Warunek potwierdzający: Wszystkie dane pojazdu są wypełnione, podano lokalizację (F02), a użytkownik nie ma innego aktywnego zgłoszenia w bazie.
- Sytuacja błędna / ograniczenie: Użytkownik posiada już aktywne zgłoszenie (status inny niż `Zakończone` lub `Odrzucone`) – system blokuje utworzenie kolejnego rekordu (ochrona przed spamem) i przekierowuje do bieżącego zgłoszenia w W03.

**F04 – Obsługa zgłoszenia i zarządzanie statusem przez dyspozytora**
- Użytkownik: Dyspozytor.
- Powiązany widok: W04 (Panel webowy dyspozytora).
- Potrzebne dane: `id`, `dyspozytor_id`, `laweta_id`, `status`, `powod_odrzucenia`, `data_zakonczenia` (tabela `Zgłoszenie`), `czy_dostepna` (tabela `Laweta`).
- Oczekiwane działanie:
  - Nowe zgłoszenia pojawiają się w W04 automatycznie (odświeżanie listy co 5–10 s z wyróżnieniem wizualnym i opcjonalnym dźwiękiem).
  - Dyspozytor przejmuje zgłoszenie do obsługi, zmieniając status z `Oczekujące na dyspozytora` na `Przyjęte` (zapisuje się `dyspozytor_id`).
  - Następnie przypisuje wolną lawetę (status `Laweta w drodze`, zapis `laweta_id`) lub kolejkuje zgłoszenie jako `Oczekujące na sprzęt`. Przypisanie lawety odbywa się w atomowej transakcji bazodanowej (warunkowa aktualizacja `czy_dostepna = false` tylko wtedy, gdy `czy_dostepna = true`), co uniemożliwia jednoczesne przypisanie tej samej lawety do dwóch zgłoszeń.
  - Odrzucenie zgłoszenia (`Odrzucone` z obowiązkowym `powod_odrzucenia`) jest dozwolone wyłącznie przed wysłaniem lawety (ze statusów `Oczekujące na dyspozytora`, `Przyjęte`, `Oczekujące na sprzęt`).
  - Zakończenie usługi (`Zakończone`) może wykonać wyłącznie dyspozytor w W04 po potwierdzeniu realizacji przez kierowcę lawety. Zmiana na `Zakończone` zapisuje `data_zakonczenia`, automatycznie ustawia `Laweta.czy_dostepna = true` i uruchamia natychmiastową pseudonimizację danych wrażliwych w rekordzie (podobnie jak `Odrzucone`).
- Warunek potwierdzający: Poprawna kolejność przejść statusów, atomowe zajęcie dostępnej lawety przy wysyłce oraz jej zwolnienie i pseudonimizacja danych po zamknięciu zgłoszenia.
- Sytuacja błędna / ograniczenie: Próba odrzucenia zgłoszenia bez podania `powod_odrzucenia`, próba odrzucenia zgłoszenia będącego już w statusie `Laweta w drodze` lub próba przypisania lawety zajętej chwilę wcześniej przez innego dyspozytora – system blokuje zapis i wyświetla komunikat walidacyjny.

**F05 – Podgląd bieżącego statusu zgłoszenia i komunikatów**
- Użytkownik: Kierowca samochodu osobowego.
- Powiązany widok: W03 (Ekran statusu aktywnego zgłoszenia).
- Potrzebne dane: `status`, `powod_odrzucenia`, `data_utworzenia` (tabela `Zgłoszenie` dla zalogowanego `uzytkownik_id`).
- Oczekiwane działanie: Użytkownik w W03 widzi aktualny etap realizacji swojego zgłoszenia (`Oczekujące na dyspozytora`, `Przyjęte`, `Oczekujące na sprzęt`, `Laweta w drodze`, `Zakończone`, `Odrzucone`) oraz komunikaty od dyspozytora. Widok pobiera aktualny stan automatycznie w tle (co 10–15 sekund) oraz natychmiast po ręcznym kliknięciu przycisku „Odśwież status”. W przypadku statusu `Odrzucone` kierowca widzi wpisany powód oraz stałą wskazówkę dotyczącą alternatywnej pomocy (kontakt z ubezpieczycielem Assistance lub inną firmą pomocy drogowej).
- Warunek potwierdzający: Status i komunikaty widoczne w W03 są zgodne z aktualnym stanem rekordu w tabeli `Zgłoszenie`.
- Sytuacja błędna / ograniczenie: Brak połączenia z internetem podczas odświeżania – aplikacja zachowuje ostatni pobrany status na ekranie i wyświetla komunikat o braku sieci z opcją ręcznego ponowienia próby.

### 6. Mapa prac dla iteracji v1

| Etap / Zadanie | Osoba odpowiedzialna | Zależność | Termin | Oczekiwany rezultat |
| :--- | :--- | :--- | :--- | :--- |
| Cel i granice v1 | Łukasz, Wojciech | README z Lab 01 | 04.11.2026 | Spisany cel v1 i wybrane funkcje MVP (F01-F05). |
| Projekt widoków (W01-W03) | Łukasz | Cel i granice v1 | 10.12.2026 | Szkice ekranów kierowcy + opis danych i błędów. |
| Projekt widoku (W04 - dyspozytor) | Wojciech | Cel i granice v1 | 10.12.2026 | Szkic panelu webowego + obsługa statusów i lawet. |
| Projekt struktury bazy danych | Wojciech | Widoki W01-W04 | 11.12.2026 | Tabele, pola, klucze PK/FK i schemat relacji 1:N. |
| Szczegółowy opis funkcji F01-F05 | Łukasz, Wojciech | Widoki i baza | 12.12.2026 | Opisy działania, warunków poprawności i błędów. |
| Sprawdzenie spójności i publikacja | Łukasz, Wojciech | Wszystkie powyższe | 16.12.2026 | Zaktualizowane README, roadmap-v1, szkice i commity. |

### 7. Kierunek kolejnej iteracji – v2

**Dodawanie zdjęć uszkodzeń (F06)**
- Cel: Ułatwienie dyspozytorowi oceny skali awarii i doboru odpowiedniego sprzętu (np. lawety z dźwigiem).
- Zmiany w widokach: Dodanie przycisku „Dodaj zdjęcie” w W02 oraz podglądu miniaturki zdjęcia w W04. W01, W03: brak zmian.
- Zmiany w danych: Nowa tabela `Zdjecie` (`id` PK, `zgloszenie_id` FK, `sciezka_pliku`, `data_dodania`) w relacji 1:N ze `Zgłoszenie`.
- Zmiany w funkcjonalnościach: Rozszerzenie F03 o opcjonalne przesyłanie zdjęć oraz mechanizm ich natychmiastowego usuwania z serwera i bazy po zakończeniu lub odrzuceniu zgłoszenia.

**Śledzenie położenia lawety na mapie (F07)**
- Cel: Zwiększenie komfortu kierowcy poprzez pokazanie realnego czasu i trasy dojazdu pomocy.
- Zmiany w widokach: Dodanie interaktywnej mapy w W03 oraz nowego prostego widoku W05 (ekran kierowcy lawety do udostępniania lokalizacji). W01, W02, W04: brak zmian.
- Zmiany w danych: Rozszerzenie istniejącej tabeli `Laweta` o pola `aktualna_szerokosc_gps` (liczba), `aktualna_dlugosc_gps` (liczba) oraz `ostatnia_aktualizacja_gps` (data i godzina).
- Zmiany w funkcjonalnościach: Dodanie nowej roli użytkownika (Kierowca lawety), cykliczne wysyłanie współrzędnych GPS i wyświetlanie pozycji lawety na mapie w W03.

**Płatności bezgotówkowe w aplikacji po zakończeniu usługi (F08)**
- Cel: Usprawnienie rozliczenia usługi na drodze bez konieczności posiadania gotówki lub terminala u kierowcy lawety.
- Zmiany w widokach: Dodanie podsumowania kosztu i przycisku „Opłać usługę” w W03 oraz pola na kwotę usługi i statusu płatności w W04. W01, W02: brak zmian.
- Zmiany w danych: Nowa tabela `Platnosc` (`id` PK, `zgloszenie_id` FK, `kwota`, `status_platnosci`, `data_platnosci`) w relacji 1:1 ze `Zgłoszenie`.
- Zmiany w funkcjonalnościach: Integracja z zewnętrzną bramką płatniczą (np. Stripe/Przelewy24), wystawianie kwoty przez dyspozytora i obsługa potwierdzenia płatności w aplikacji kierowcy.
