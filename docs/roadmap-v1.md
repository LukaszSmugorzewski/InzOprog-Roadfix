
### 1. Cel i granice wersji v1
   
- Tytuł projektu: Roadfix – aplikacja mobilna dla kierowców do szybszego wzywania pomocy drogowej.
- Główny odbiorca: Kierowcy samochodów osobowych potrzebujący pomocy technicznej na drodze oraz dyspozytorzy firmy pomocy drogowej.
- Główny cel v1: Umożliwienie kierowcy szybkiego wysłania zgłoszenia awarii z lokalizacją i danymi auta oraz zapewnienie dyspozytorowi możliwości jego obsługi.

Efekt dla użytkownika w v1:
W pierwszej wersji kierowca zakłada konto przypisane do numeru telefonu i w razie awarii wysyła zgłoszenie kilkoma kliknięciami, bez konieczności szukania numeru do pomocy drogowej. 
System pobiera jego lokalizację GPS lub pozwala wpisać adres ręcznie, a także zbiera podstawowe dane pojazdu ułatwiające identyfikację.
Dyspozytor natychmiast widzi zgłoszenie w swoim panelu webowym i zmienia jego status np. na Przyjęte lub Laweta w drodze. 
Dzięki temu kierowca ma pewność, że pomoc została wezwana i zna bieżący etap realizacji swojego zgłoszenia.

Wybrane funkcje MVP (v1): F01, F02, F03, F04, F05.   

Odłożone do kolejnych iteracji (v2+): 
- F06 (dodawanie zdjęć zdarzenia), 
- F07 (śledzenie lawety na mapie), 
- F08 (płatności kartą w aplikacji). 

### 2. Widoki wstęp

| Widok | Potrzebne dane | Funkcjonalność |
| :--- | :--- | :--- |
| **W01 Logowanie i rejestracja** | Użytkownik | F01 Rejestracja i logowanie numerem telefonu. |
| **W02 Formularz wezwania pomocy** | Użytkownik, Zgłoszenie | F02 Podanie lokalizacji (GPS/ręcznie), F03 Wysłanie danych pojazdu. |
| **W03 Status aktywnego zgłoszenia** | Zgłoszenie | F05 Podgląd aktualnego statusu i komunikatów. |
| **W04 Panel dyspozytora** | Użytkownik, Dyspozytor, Zgłoszenie, Laweta | F04 Odbiór zgłoszenia, przypisanie lawety i zmiana statusu. |

### 3. Widoki

**W01 – Ekran logowania i rejestracji**
- Kto korzysta i po co: Kierowca – żeby założyć konto na swój numer telefonu albo zalogować się do aplikacji przed wezwaniem pomocy.   
- Dane wprowadzane: Numer telefonu (login), e-mail (tylko przy rejestracji, do kontaktu), hasło oraz kod weryfikacyjny SMS.   
- Dane wyświetlane: Logo Roadfix, przełącznik „Logowanie / Rejestracja”, pola formularza i przycisk zatwierdzający.   
- Po poprawnym działaniu: Aplikacja przenosi kierowcę do formularza zgłoszenia (W02) albo od razu do ekranu statusu (W03), jeśli ma już aktywne wezwanie.   
- Po błędzie: Wyświetla się czerwony komunikat pod formularzem, np. „Błędny numer telefonu lub hasło”, „Kod SMS jest nieprawidłowy” albo „Konto na ten numer już istnieje”.  

**W02 – Formularz wezwania pomocy**
- Kto korzysta i po co: Kierowca – żeby szybko podać, gdzie stoi i jakim autem jedzie, a potem wysłać zgłoszenie do firmy.   
- Dane wprowadzane: Lokalizacja (pobierana automatycznie z GPS albo wpisywana ręcznie jako adres/punkt orientacyjny), marka auta, kolor, numer rejestracyjny.  
- Dane wyświetlane: Nagłówek z przyciskiem „Wyloguj”, status pobrania GPS (np. „Pobrano współrzędne” lub pole na ręczny adres), pola na dane pojazdu i duży przycisk „Wezwij pomoc”.   
- Po poprawnym działaniu: Zgłoszenie zapisuje się w bazie ze statusem „Oczekujące na dyspozytora”, a ekran automatycznie przełącza się na widok statusu (W03).  
- Po błędzie:
  - Brak zgody na GPS lub brak sygnału – komunikat „Nie udało się pobrać GPS, wpisz adres ręcznie” i odblokowanie pola tekstowego.  
  - Puste pola auta – komunikat „Uzupełnij wszystkie dane pojazdu”.   
  - Próba wysłania kolejnego zgłoszenia – komunikat „Masz już jedno aktywne zgłoszenie”.

**W03 – Status aktywnego zgłoszenia**
- Kto korzysta i po co: Kierowca – żeby sprawdzić, na jakim etapie jest jego wezwanie i czy laweta już wyjechała.   
- Dane wprowadzane: Brak (tylko kliknięcie przycisku „Odśwież status”).   
- Dane wyświetlane: Aktualny status zgłoszenia (np. „Oczekujące na dyspozytora”, „Przyjęte”, „Oczekujące na sprzęt”, „Laweta w drodze”), podsumowanie podanych danych auta i lokalizacji, ewentualny komunikat od dyspozytora (np. powód odrzucenia) oraz przycisk „Odśwież”.   
- Po poprawnym działaniu: Po kliknięciu „Odśwież” (lub po wejściu na ekran) pokazuje się aktualny status z bazy. Gdy status zmieni się na „Zakończone” lub „Odrzucone”, pojawia się przycisk powrotu do nowego zgłoszenia (W02).   
- Po błędzie: Brak zasięgu/internetu – komunikat „Brak połączenia z serwerem. Sprawdź internet i spróbuj ponownie”.   

**W04 – Panel dyspozytora (widok webowy)**
- Kto korzysta i po co: Dyspozytor – żeby odbierać nowe wezwania od kierowców, ręcznie przypisywać dostępną lawetę i zmieniać statusy.   
- Dane wprowadzane: Wybór nowego statusu z listy, wybór dostępnej lawety z listy oraz opcjonalny powód odrzucenia.   
- Dane wyświetlane: Pasek górny z przyciskiem „Wyloguj”, tabela/lista aktywnych zgłoszeń (numer telefonu kierowcy, współrzędne GPS lub ręczny adres, dane auta, aktualny status) oraz przyciski zapisu zmian przy każdym wierszu.   
- Po poprawnym działaniu: Zmiana zapisuje się w bazie i wyskakuje komunikat „Zaktualizowano status zgłoszenia”. Po ustawieniu „Zakończone” lub „Odrzucone” zgłoszenie znika z listy aktywnych (dane wrażliwe nie są już widoczne).  
- Po błędzie: Próba ustawienia statusu „Odrzucone” bez wpisania powodu blokuje zapis i pokazuje komunikat „Wpisz powód odrzucenia zgłoszenia”.

### 4. Struktura bazy danych

| Tabela | Podstawowe pola |
| :--- | :--- |
| **Użytkownik** | `id` (PK, liczba), `numer_telefonu` (tekst), `email` (tekst), `haslo_hash` (tekst), `czy_zweryfikowany` (wartość logiczna), `data_utworzenia` (data i godzina) |
| **Dyspozytor** | `id` (PK, liczba), `login` (tekst), `haslo_hash` (tekst), `imie_nazwisko` (tekst) |
| **Laweta** | `id` (PK, liczba), `nr_rejestracyjny` (tekst), `opis_pojazdu` (tekst), `czy_dostepna` (wartość logiczna) |
| **Zgłoszenie** | `id` (PK, liczba), `uzytkownik_id` (FK, liczba), `dyspozytor_id` (FK, liczba - opcjonalny), `laweta_id` (FK, liczba - opcjonalny), `szerokosc_gps` (liczba), `dlugosc_gps` (liczba), `adres_reczny` (tekst), `marka_pojazdu` (tekst), `kolor_pojazdu` (tekst), `nr_rejestracyjny_pojazdu` (tekst), `status` (tekst), `powod_odrzucenia` (tekst), `data_utworzenia` (data i godzina), `data_zakonczenia` (data i godzina) |

**Relacje i krotności:**
- `Użytkownik` -> `Zgłoszenie` (1:N)
- `Dyspozytor` -> `Zgłoszenie` (1:N)
- `Laweta` -> `Zgłoszenie` (1:N)

### 5. Funkcjonalności MVP v1

**F01 – Rejestracja i logowanie użytkownika**

- Użytkownik: Kierowca samochodu osobowego.
- Powiązany widok: W01 (Ekran rejestracji i logowania).
- Potrzebne dane: numer_telefonu, email, haslo_hash, czy_zweryfikowany (tabela Użytkownik).
- Oczekiwane działanie: Użytkownik w W01 podaje numer telefonu, adres e-mail oraz hasło, a następnie potwierdza numer kodem weryfikacyjnym. System zapisuje rekord w tabeli Użytkownik (ustawiając czy_zweryfikowany = true) i po zalogowaniu przenosi użytkownika do W02.
- Warunek potwierdzający: Numer telefonu ma poprawny format, nie istnieje jeszcze w bazie, a kod weryfikacyjny jest poprawny.
- Sytuacja błędna / ograniczenie: Próba rejestracji na już zajęty numer telefonu lub wpisanie błędnego kodu weryfikacyjnego – system blokuje utworzenie konta i wyświetla odpowiedni komunikat.

**F02 – Udostępnienie lokalizacji zdarzenia (GPS lub adres ręczny)**

- Użytkownik: Kierowca samochodu osobowego.
- Powiązany widok: W02 (Formularz wezwania pomocy).
- Potrzebne dane: szerokosc_gps, dlugosc_gps, adres_reczny (tabela Zgłoszenie).
- Oczekiwane działanie: Po uruchomieniu formularza w W02 aplikacja automatycznie pobiera współrzędne GPS z urządzenia. Jeśli sygnał jest niedostępny lub użytkownik odmówi dostępu do lokalizacji, wpisuje adres ręcznie. Dane są przygotowane do zapisu w tabeli Zgłoszenie.
- Warunek potwierdzający: Zgłoszenie zawiera poprawne współrzędne GPS albo niepusty tekst w polu adres_reczny.
- Sytuacja błędna / ograniczenie: Brak dostępu do GPS przy jednoczesnym pozostawieniu pustego pola adresu – system blokuje przejście dalej i informuje o konieczności podania lokalizacji.

**F03 – Podanie danych pojazdu i wysłanie zgłoszenia**

- Użytkownik: Kierowca samochodu osobowego.
- Powiązany widok: W02 (Formularz wezwania pomocy) oraz W03 (Ekran statusu zgłoszenia).
- Potrzebne dane: uzytkownik_id, marka_pojazdu, kolor_pojazdu, nr_rejestracyjny_pojazdu, status, data_utworzenia (tabela Zgłoszenie).
- Oczekiwane działanie: Użytkownik w W02 wpisuje markę, kolor oraz numer rejestracyjny auta i zatwierdza wezwanie. System zapisuje nowy rekord w tabeli Zgłoszenie ze statusem Oczekujące na dyspozytora i przekierowuje użytkownika do W03.
- Warunek potwierdzający: Wszystkie dane pojazdu są wypełnione, a użytkownik nie ma innego aktywnego zgłoszenia w bazie.
- Sytuacja błędna / ograniczenie: Użytkownik posiada już aktywne zgłoszenie (status inny niż Zakończone lub Odrzucone) – system blokuje utworzenie kolejnego rekordu (ochrona przed spamem) i wyświetla komunikat z przekierowaniem do bieżącego zgłoszenia w W03.

**F04 – Obsługa zgłoszenia i zarządzanie statusem przez dyspozytora**

- Użytkownik: Dyspozytor.
- Powiązany widok: W04 (Panel webowy dyspozytora – lista i szczegóły zgłoszenia).
- Potrzebne dane: id, dyspozytor_id, laweta_id, status, powod_odrzucenia, data_zakonczenia (tabela Zgłoszenie), czy_dostepna (tabela Laweta).
- Oczekiwane działanie: Dyspozytor odbiera zgłoszenie w W04, zmienia jego status na Przyjęte (zapis dyspozytor_id), a następnie przypisuje wolną lawetę (status Laweta w drodze, zapis laweta_id) lub kolejkuje je jako Oczekujące na sprzęt. Na koniec zamyka zgłoszenie jako Zakończone lub Odrzucone (z podaniem powodu), co uruchamia anonimizację danych wrażliwych w rekordzie.
- Warunek potwierdzający: Nowy status zostaje zapisany w tabeli Zgłoszenie, a przy przypisywaniu lawety jej pole czy_dostepna ma wartość true.
- Sytuacja błędna / ograniczenie: Próba odrzucenia zgłoszenia bez wypełnienia pola powod_odrzucenia lub próba przypisania już zajętej lawety – system blokuje zapis i wyświetla komunikat walidacyjny.

**F05 – Podgląd bieżącego statusu zgłoszenia i komunikatów**

- Użytkownik: Kierowca samochodu osobowego.
- Powiązany widok: W03 (Ekran statusu aktywnego zgłoszenia).
- Potrzebne dane: status, powod_odrzucenia, data_utworzenia (tabela Zgłoszenie dla zalogowanego uzytkownik_id).
- Oczekiwane działanie: Użytkownik w W03 widzi aktualny etap realizacji swojego zgłoszenia (np. Przyjęte, Oczekujące na sprzęt, Laweta w drodze) oraz dodatkowe komunikaty od dyspozytora (w tym powód ewentualnego odrzucenia). Widok aktualizuje się po zmianach w bazie.
- Warunek potwierdzający: Status i komunikaty widoczne w W03 są zgodne z aktualnym stanem rekordu w tabeli Zgłoszenie.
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
- Zmiany w danych: Nowa tabela Zdjecie (id PK, zgloszenie_id FK, sciezka_pliku, data_dodania) w relacji 1:N ze Zgłoszenie.
- Zmiany w funkcjonalnościach: Rozszerzenie F03 o opcjonalne przesyłanie zdjęć oraz mechanizm ich usuwania po zakończeniu lub odrzuceniu zgłoszenia.

**Śledzenie położenia lawety na mapie (F07)**
- Cel: Zwiększenie komfortu kierowcy poprzez pokazanie realnego czasu i trasy dojazdu pomocy.
- Zmiany w widokach: Dodanie interaktywnej mapy w W03 oraz nowego prostego widoku W05 (ekran kierowcy lawety do udostępniania lokalizacji). W01, W02, W04: brak zmian.
- Zmiany w danych: Rozszerzenie istniejącej tabeli Laweta o pola aktualna_szerokosc_gps (liczba), aktualna_dlugosc_gps (liczba) oraz ostatnia_aktualizacja_gps (data i godzina).
- Zmiany w funkcjonalnościach: Dodanie nowej roli użytkownika (Kierowca lawety), cykliczne wysyłanie współrzędnych GPS i wyświetlanie pozycji lawety na mapie w W03.

**Płatności bezgotówkowe w aplikacji po zakończeniu usługi (F08)**
- Cel: Usprawnienie rozliczenia usługi na drodze bez konieczności posiadania gotówki lub terminala u kierowcy lawety.
- Zmiany w widokach: Dodanie podsumowania kosztu i przycisku „Opłać usługę” w W03 oraz pola na kwotę usługi i statusu płatności w W04. W01, W02: brak zmian.
- Zmiany w danych: Nowa tabela Platnosc (id PK, zgloszenie_id FK, kwota, status_platnosci, data_platnosci) w relacji 1:1 ze Zgłoszenie.
- Zmiany w funkcjonalnościach: Integracja z zewnętrzną bramką płatniczą (np. Stripe/Przelewy24), wystawianie kwoty przez dyspozytora i obsługa potwierdzenia płatności w aplikacji kierowcy.
