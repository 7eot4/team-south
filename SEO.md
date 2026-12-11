# SEO strony TEAM SOUTH

Stan: 11.12.2026. Adres główny: https://7eot4.github.io/team-south/.

## Wdrożone zmiany

- Usunięto historyczne `noindex,nofollow`; HTML dopuszcza indeksowanie i śledzenie odnośników.
- `seo.json` ustala adres główny, tytuł, opis oraz potwierdzone dane firmy. Build generuje spójne metadane, adres canonical bez parametrów wersji, dane JSON-LD i `dist/sitemap.xml`.
- Tytuł i widoczny opis oferty wymieniają rzeczywiste usługi oraz Niedźwiedź. Zachowano jeden H1 i zatwierdzony układ strony; nie dodano niewidocznych słów kluczowych ani niepotwierdzonych lokalizacji.
- Dane `GeneralContractor`, `WebSite` i `WebPage` zawierają powiązane identyfikatory. Telefon, e-mail i adres są zgodne z widocznym kontaktem i pierwotną stroną firmy. Nie dodano wymyślonych godzin otwarcia, ocen, opinii, cen ani profili społecznościowych. Kalkulator nadal podaje orientacyjne referencje, a nie oficjalny cennik firmy.
- Podgląd linku wykorzystuje istniejące zdjęcie 1200 × 630 z galerii firmy, poprawne metadane Open Graph i Twitter Card. Obraz nie jest przypisany do konkretnej, niepotwierdzonej inwestycji.
- Pierwszy kadr filmu jest pobierany z wysokim priorytetem. Zachowano ostatnio zaakceptowaną jakość filmu i ustawienia ograniczenia ruchu.
- Przyciemniono zbyt jasne teksty pomocnicze i zwiększono obszary klikania wskazane przez audyt. Usunięto `content-visibility` z całych sekcji: rozmiar zastępczy zniekształcał pomiary pozycji formularza, kalkulatora i stopki. Obrazy nadal korzystają z odroczonego ładowania.

## Indeksowanie na GitHub Pages

Google odczytuje `robots.txt` z katalogu głównego hosta, czyli `https://7eot4.github.io/robots.txt`, a nie z `/team-south/robots.txt`. Ten adres zwracał 404 podczas kontroli; według zasad Google brak pliku nie blokuje indeksowania. Nie utworzono pozornego pliku robots w podkatalogu ani nie zmieniono innych repozytoriów na koncie.

Audyt Lighthouse odczytuje plik robots przez interfejs sieciowy przeglądarki. CSP dopuszcza połączenie wyłącznie z dokładnym adresem `https://7eot4.github.io/robots.txt`; pozostałe połączenia pozostają zablokowane. Nie wprowadzono ogólnego `connect-src 'self'` ani dostępu do zewnętrznych serwerów. JSON-LD ma własny dokładny hash CSP; oba wykonywalne skrypty nadal wymagają zgodności SRI. Nie włączono `unsafe-inline` ani `unsafe-eval`.

Mapa strony zawiera tylko rzeczywistą stronę główną — bez kotwic sekcji, parametrów wersji, wymyślonych podstron i dat modyfikacji. Link do mapy jest w HTML. Rejestracja i przesłanie mapy w Google Search Console nie zostały wykonane ani potwierdzone. Obecny canonical wskazuje aktualną publikację; pierwotne `teamsouth.pl` nadal istnieje. Google sam wybiera, którą wersję uzna za główną. Przepięcie domeny lub wyłączenie pierwotnej witryny pozostają poza tym zadaniem.

## Weryfikacja

Lighthouse 13.8.0: audyt publicznej wersji przed zmianami wykazał SEO 58/100 (`noindex` i zablokowany przez CSP odczyt robots). W lokalnym audycie po poprawkach dostępność i dobre praktyki osiągnęły po 100/100. Wynik SEO na lokalnym hoście wynosi 92/100, ponieważ dokładny wyjątek CSP obejmuje produkcyjny adres robots, a nie dowolny serwer testowy. Raport końcowy musi dotyczyć publicznego adresu.

Końcowy audyt publicznego `https://7eot4.github.io/team-south/`, Lighthouse 13.8.0, 11.12.2026, po wdrożeniu zmian `6a601c2`:

| Kategoria | Telefon | Komputer |
| --- | ---: | ---: |
| SEO | 100/100 | 100/100 |
| Dostępność | 100/100 | 100/100 |
| Dobre praktyki | 100/100 | 100/100 |
| Wydajność | 98/100 | 100/100 |
| LCP (główna treść widoczna) | 2,4 s | 0,4 s |
| CLS (przesunięcia układu) | 0 | 0 |

Pomiary wykonano kolejno, w domyślnym symulowanym profilu mobilnym oraz z `--preset=desktop`, w Chrome, bez równoległych testów przeglądarkowych. Pełne wyniki: `.local/seo/live-mobile.report.html`, `.local/seo/live-mobile.report.json`, `.local/seo/live-desktop.report.html`, `.local/seo/live-desktop.report.json`. Nie pomijano żadnego audytu kategorii SEO; canonical został zaliczony, a brak pliku robots (404 w katalogu głównym hosta) jest prawidłowo traktowany jako brak ograniczeń. Ręczna kontrola danych uporządkowanych w oficjalnym Rich Results Test nie została wykonana: sprawdzono poprawność JSON, wymagane dane firmy, widoczność danych kontaktowych i powiązania obiektów lokalnym testem. Wynik Lighthouse nie zastępuje tej oddzielnej kontroli Google.

Powtarzalne kontrole:

```powershell
python build.py
python verify.py
python tests/seo_static.py
python tests/security_static.py
node --check dist/app.js
$env:CHROME_PATH='C:\Program Files\Google\Chrome\Application\chrome.exe'
npm.cmd exec --yes --package lighthouse@13.8.0 -- lighthouse https://7eot4.github.io/team-south/ --only-categories=performance,accessibility,best-practices,seo --chrome-flags="--headless=new --no-sandbox" --output=json --output=html --output-path=.local/seo/live-mobile
```

Pełne raporty robocze pozostają w ignorowanym `.local/seo`. Kontrola `tests/seo_static.py` działa także w GitHub Actions przed publikacją. Wynik laboratoryjny nie oznacza gwarancji pozycji, indeksowania, wyróżnionych wyników Google ani wyniku Core Web Vitals od rzeczywistych użytkowników.

## Źródła

- [Poradnik SEO Google](https://developers.google.com/search/docs/fundamentals/seo-starter-guide).
- [Dane lokalnej firmy](https://developers.google.com/search/docs/appearance/structured-data/local-business).
- [Położenie i interpretacja robots.txt](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec).
- [Ocena canonical w Lighthouse](https://developer.chrome.com/docs/lighthouse/seo/canonical).
- [Dane kontaktowe i oferta pierwotnej strony](https://teamsouth.pl/).
