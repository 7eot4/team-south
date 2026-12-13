# TEAM SOUTH — audyt obecności w sieci i rozbudowa podglądu

## Uproszczenie strony — 13.12.2026

Cel: krótsza droga od oferty i realizacji do kontaktu, bez powielania tych samych instrukcji i narzędzi. Zachowano zatwierdzony wygląd, film w tle, wszystkie pięć usług, galerię, kalkulator z wymiarami, formularz, interaktywne przyciski kontaktu i przygotowanie wiadomości WhatsApp.

- Skrócono wprowadzenia, opisy usług, opis firmy, odpowiedzi na pytania i instrukcje formularza. Tekst szablonu w obrębie `body`, bez skryptów, stylów oraz fallbacków `noscript`: 1336 → 1009 słów, mniej o 327 (24,5%). Metryka obejmuje też zamknięte sekcje i okna; nie oznacza odsetka treści aktualnie widocznej na ekranie.
- Usunięto drugi obmiar z kontaktu; powierzchnię i objętość nadal liczy główny kalkulator. Usunięto odpowiadający mu kod, style i nieaktualny test. Scenariusze wymiarowania głównego kalkulatora pozostają w `tests/estimate_check.py`.
- Wskazówki do pierwszej rozmowy skupiono w sekcji pytań; usunięto ich powtórzenia przy usługach oraz pytanie powtarzające instrukcję wysyłania formularza. Zachowano ostatnio dodane karty Miejsce / Zakres / Skala.
- Mapa i dodatkowe narzędzia kontaktu są rozwijane na żądanie. Telefon, e-mail i WhatsApp pozostają bezpośrednio widoczne. Mapa nie łączy się z Google po samym rozwinięciu — wymaga kliknięcia osobnego przycisku.
- Niepodłączone profile Facebook, Instagram i LinkedIn pozostawiono raz, w nagłówku, zgodnie z wcześniejszym zleceniem. Stopka zawiera działający WhatsApp zamiast powtórzonego kompletu przycisków otwierających komunikat.
- Przy realizacjach zachowano dwa opisy z odnośnikami do publikacji i datami. Usunięto zagnieżdżoną, powieloną listę z pierwotnej strony. Status prac w Łososinie jest wyraźnie odniesiony do publikacji z 23.10.2026, bez deklaracji aktualnego zakończenia.
- Zachowano informacje o cenach referencyjnych, kwotach netto, wyłączeniach i samodzielnym wysłaniu wiadomości. Uproszczenie nie zmienia stawek kalkulatora, zasad przetwarzania danych ani deklarowanego obszaru dojazdu.

Poniżej pozostaje archiwalny audyt źródeł z 29.10.2026.

Data przeglądu: 29.10.2026. Podgląd: https://7eot4.github.io/team-south/. Oryginalna domena pozostaje bez zmian.

## Ustalenia i źródła

### Strona firmy

Źródło: https://teamsouth.pl/ — sprawdzono treść, odnośniki, kod galerii i widok w przeglądarce. Oryginalne logo to czarny znak geometryczny z napisem TEAM SOUTH. Zastąpiło wcześniejszy roboczy monogram TS w nagłówku i stopce; favicon pochodzi z symbolu tego samego logo.

Strona udostępnia pięć obszarów: roboty ziemne, brukarstwo, infrastrukturę drogową, place zabaw oraz parki i tereny zielone. Podaje sprzęt, pięć opisów wcześniejszych prac i kontakt. Zachowano te informacje, bez dopisywania cennika, liczby pracowników, czasu reakcji, gwarancji lub dostępności terminów.

Z kodu galerii odczytano 32 adresy zdjęć. Są tam różne formaty, podobne ujęcia oraz ilustracje ogólne. Wybrano 16 zdjęć nawierzchni, sprzętu, rekreacji i zieleni. Nazwy podpisów opisują to, co widać na zdjęciu. Nie ma potwierdzonego powiązania pojedynczych fotografii z nazwami inwestycji, dlatego galeria nie przypisuje im miejscowości ani klientów. Nie użyto przypadkowych zdjęć z innych serwisów.

Treść „działa od 2 lat” jest zależna od daty i nie została przeniesiona. Odnośnik do wizytówki Rzetelna Firma pochodzi z witryny firmy: https://wizytowka.rzetelnafirma.pl/AFZCR8VD6IS7L2RT. Dostęp narzędzia badawczego do wizytówki był ograniczony; sam link nie jest traktowany jako weryfikacja bieżącego certyfikatu, płynności ani sytuacji finansowej firmy.

### Social media i katalogi

Sprawdzono odnośniki na stronie oraz wyszukiwanie po domenie, nazwie, miejscowości, nazwisku i telefonie, w tym zapytania ograniczone do Facebooka i Instagrama. W dostępnym HTML i wyrenderowanej stronie nie ma odnośników do Facebooka, Instagrama, LinkedIn ani TikToka. W wyszukiwaniu nie uzyskano wystarczającego dowodu wskazującego oficjalny profil firmy.

To nie dowodzi, że profile nie istnieją — mogą być nieindeksowane, inaczej nazwane lub ograniczone logowaniem. Nie dodano niezweryfikowanych kont, zmyślonych postów, liczników obserwujących ani ocen. Zgodnie z uzupełnieniem briefu przygotowano interaktywne ikony Facebooka, Instagrama i LinkedIna bez adresów. Kliknięcie otwiera informację o niepodłączonym profilu i podaje kontakt telefoniczny/mailowy. Nie otwiera zewnętrznej platformy i nie udaje aktywnego konta. Po potwierdzeniu adresów można podłączyć właściwe profile.

Grafiki platform: Bootstrap Icons (https://github.com/twbs/icons), licencja MIT dołączona w `dist/assets/icons/LICENSE.txt`. Ikony są lokalne i nie pobierają skryptów platform społecznościowych.

W wynikach występują co najmniej dwa profile Oferteo: https://www.oferteo.pl/team-south/firma/6406362 oraz https://www.oferteo.pl/team-south-kowalczyk/firma/5122321. Różnią się opisem i opiniami. Bez bezpośredniego potwierdzenia firmy nie połączono ich ocen i nie przeniesiono referencji na stronę. Nie użyto serwisów opinii pracowniczych jako opinii klientów.

### Publiczne informacje o inwestycjach

- Gmina Limanowa: https://www.gminalimanowa.pl/aktualnosci/2026/07/nowy-plac-zabaw-w-sowlinach — publikacja 09.07.2026 wskazuje wykonawcę TEAM SOUTH i odbiór robót 08.07.2026; zakres obejmuje nawierzchnię i urządzenia rekreacyjne. Na stronie dodano krótki opis i odnośnik do źródła.
- Gmina Łososina Dolna: https://lososina.pl/pl/206/3358/miejsce-dla-kazdego-przestrzen-dla-wszystkich-%E2%80%93-tak-zmienia-sie-otoczenie-urzedu-gminy-.html — publikacja 23.10.2026 wymienia TEAM SOUTH jako wykonawcę robót ziemnych, brukarskich i nasadzeń. Opis dotyczy prac w toku według publikacji. Nie oznaczono inwestycji jako ukończonej.
- Wynik zamówienia na e-Zamówienia: https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/2026%2FBZP%2000216350%2F01 — pomocnicze potwierdzenie nazwy wykonawcy. Kwoty umów i dane rejestrowe nie są potrzebne w tym podglądzie i nie zostały wyeksponowane.

Nie kopiowano zdjęć samorządowych, nazw osób uczestniczących w odbiorach ani szczegółów finansowania. Zdjęcia z firmowej galerii nie ilustrują opisów Sowlin i Łososiny jako domniemane zdjęcia tych inwestycji.

## Wdrożone usprawnienia

1. Oryginalne logo w nagłówku i stopce, favicon na podstawie oryginalnego znaku.
2. Pierwszy ekran ze zdjęciem z galerii firmy, konkretnymi zakresami prac i przejściem do zapytania.
3. Pięć przełączanych zakresów usług ze zdjęciem, opisem, zakresem i informacją, co przygotować do rozmowy. Wybór przekazuje usługę do kreatora.
4. Galeria 16 fotografii, cztery filtry tematyczne, licznik widocznych zdjęć i stopniowe pokazywanie kolejnych. Podgląd zdjęć w oknie modalnym ze strzałkami, klawiszem Esc i powrotem fokusu.
5. Dwie publikacje samorządowe z datami i bezpośrednimi źródłami; rozwijana lista pozostałych prac wymienionych przez firmę.
6. Kreator zapytania: zakres, rodzaj inwestora, miejscowość, orientacyjny rozmiar, termin, opis i informacja o dokumentacji. Walidacja pól, cofanie i wyczyszczenie danych.
7. Podsumowanie zapytania, kopiowanie, plik TXT oraz otwarcie w aplikacji pocztowej. Długi link pocztowy zastępuje czytelna wskazówka, aby skopiować/pobrać treść. Brak pozornej wysyłki lub rezerwacji.
8. Pomocnik powierzchni i objętości prostokątnego obszaru; kontrola dodatnich wymiarów i przeniesienie wyniku do zapytania. To wynik geometryczny, bez ceny i bez założeń konstrukcyjnych.
9. FAQ w rozwijanych sekcjach; prosty kontakt telefoniczny, e-mail, plik vCard, kopiowanie adresu, udostępnianie strony i wyznaczanie trasy. Trzy interaktywne ikony społecznościowe z informacją o braku podłączonych profili.
10. Mapa Google ładowana tylko po kliknięciu. Brak zewnętrznych zapytań przy pierwszym wczytaniu strony poza hostingiem.
11. Na telefonie stały pasek kontaktowy, menu zamykane po wyborze sekcji, aktywna sekcja i pasek postępu przewijania.
12. Obsługa klawiatury, widoczny fokus, etykiety formularza, komunikaty statusu, ograniczenie animacji według ustawień użytkownika, podstawowa oferta/kontakt/galeria także przy wyłączonym JavaScript.
13. Zdjęcia WebP w dwóch rozdzielczościach, ładowanie galerii na żądanie przewijania, wymiary obrazów i responsywny dobór zdjęć. Fonty lokalne z licencją OFL; brak zewnętrznego Google Fonts.
14. Metadane udostępniania z podglądem JPEG, język polski, kolor przeglądarki i opis strony. Podgląd zachowuje `noindex,nofollow`, aby nie konkurować z domeną firmy.
15. Powtarzalny build z jednego źródła i kontrole plików przed każdym wdrożeniem GitHub Pages. Brak panelu użytkowników, zbędnej bazy i zależności wymaganych do hostingu.

## Granice działania

Kreator nie jest systemem obsługi zleceń. Dane pozostają w bieżącej karcie, bez analityki, cookies aplikacyjnych, localStorage lub automatycznej wysyłki. Użytkownik decyduje o skopiowaniu, pobraniu lub przekazaniu treści do swojej poczty. Dostawca hostingu i uruchomione na żądanie usługi zewnętrzne mają własne zasady przetwarzania żądań.

Materiały graficzne pochodzą z publicznej strony firmy; nie zweryfikowano odrębnie ich autorstwa/licencji. Przed zastąpieniem strony produkcyjnej firma powinna potwierdzić prawa do zdjęć i opisy realizacji. Podgląd nie zmienia domeny ani danych w systemach firmy.

## Najbardziej wartościowe dalsze uzupełnienie

Przekazanie przez firmę potwierdzonych adresów profili społecznościowych oraz listy zdjęć z nazwami i datami realizacji pozwoli dodać właściwe profile i pełne opisy konkretnych inwestycji. Nie wymaga to przebudowy obecnego układu.
