# Film z drona w pierwszej sekcji

Zakres testu WebKit: potwierdzono start odtwarzania i pauzę z publicznej strony; długi test pełnego cyklu oraz sztuczne przewijanie zawieszały automatyzację Windows WebKit, więc nie stanowią zaliczonego sprawdzenia pętli w tym silniku. Zmianę cyklu pętli potwierdzono w Edge i Firefox. Fizyczny iPhone pozostaje niesprawdzony.

Materiał pochodzi z filmu już używanego na stronie TEAM SOUTH:
https://teamsouth.pl/_/mediaLibrary/4655816_Digger_Soil_Land_1280x720-lw4qpnv2.mp4

Odczyt i przygotowanie: 11.12.2026. Film oryginalny ma 24,39 s, rozdzielczość 1280 × 720 i rozmiar 15 718 592 B. Jest to materiał z pierwotnej strony; nie przedstawiamy go jako dodatkowo potwierdzonej realizacji firmy.

W katalogu `dist/assets` są dwie wersje H.264/MP4 bez dźwięku, z odcieniami szarości i układem MP4 umożliwiającym rozpoczęcie odtwarzania przed pobraniem całego pliku:

- `hero-drone-hq.mp4`: 1280 × 720, 29,97 kl./s, 10 836 693 B.
- `hero-drone-mobile-hq.mp4`: 960 × 540, 29,97 kl./s, 5 601 430 B.
- `hero-drone-poster-hq.webp`: nieruchomy pierwszy kadr, 1280 × 720, 191 898 B.

Normalny build nie wymaga FFmpeg. Przygotowane pliki są wersjonowane. Oryginał i narzędzia robocze pozostają w ignorowanym `.local/video/`. Materiał skompresowano FFmpeg z pakietu `imageio-ffmpeg` pobranego z PyPI, bez instalowania go jako zależności produkcyjnej. Zachowano pełną długość i oryginalną liczbę klatek filmu. Ustawienia: H.264 `yuv420p`, `preset slow`, bez audio i metadanych, `+faststart`; wersja duża CRF 20, maxrate 3500k, bufsize 7000k; mała CRF 21, maxrate 1800k, bufsize 3600k. Odcienie szarości przez `hue=s=0`; bez sztucznego zwiększania rozdzielczości. Kadr WebP quality 80.

Na prośbę użytkownika priorytetem jest lepsza jakość. Poprzednia wersja miała 20 kl./s oraz 1,6 MB / 0,6 MB, co powodowało utratę szczegółów gruntu. Porównanie całego filmu z oryginałem w odcieniach szarości, po wyrównaniu obu plików do 20 kl./s: podobieństwo luminancji SSIM Y wzrosło z 0,8025 do 0,9783 (1 oznacza identyczność). Nowa wersja zachowuje też pełne 29,97 kl./s. Ceną jest większy transfer. Nowe nazwy plików wymuszają pobranie poprawionej wersji zamiast starej kopii z pamięci przeglądarki.

Wideo wypełnia tło całej sekcji wejściowej. Ciemna warstwa pod tekstem stabilizuje kontrast również na jasnych kadrach. Na ekranach do 800 px wybierany jest tylko mniejszy plik. Odtwarzanie rusza po pierwszym wyświetleniu strony, bez dźwięku i w pętli. Przycisk pozwala zatrzymać i wznowić film. Wyjście poza sekcję lub ukrycie karty zatrzymuje odtwarzanie; ręczne zatrzymanie jest respektowane przy powrocie.

Przy systemowym ograniczeniu ruchu albo włączonym oszczędzaniu danych źródło MP4 nie jest automatycznie pobierane. Użytkownik może świadomie uruchomić film przyciskiem. Przy braku JavaScript, zablokowanym odtwarzaniu lub błędzie pliku pozostaje nieruchome tło i działające odnośniki. Film jest dekoracyjny, wyłączony z drzewa dostępności; przycisk ma własną etykietę i obsługę klawiatury.

Polityka CSP dopuszcza multimedia wyłącznie z własnej domeny (`media-src 'self'`). Nie dodano zewnętrznego odtwarzacza, śledzenia ani żądań do pierwotnej witryny podczas wizyty.

Budżet materiału po zmianie jakości: duży film do 12 MB, mały do 6 MB, pierwszy kadr do 250 kB. W pomiarze pierwszego ekranu zwykłe zasoby pozostają mierzone oddzielnie od świadomie dodanego strumienia wideo; czas pojawienia się głównej treści i stabilność układu nadal podlegają dotychczasowym limitom. Odtwarzanie, pętla, zatrzymanie, tryby ograniczone i awaria pliku są sprawdzane w `tests/video_check.py`. Poniższe pomiary wydajności dotyczą poprzedniej, mocniej skompresowanej wersji; nie są wynikami nowej wersji HQ.

Weryfikacja 11.12.2026: odtwarzanie i zapętlenie potwierdzone w Edge i Firefox. Lokalny serwer testowy w WebKit na Windows zgłasza MEDIA_ERR_SRC_NOT_SUPPORTED (kod 4); sprawdzono działające tło zastępcze. Z publicznego hostingu obsługującego żądania zakresowe dodatkowo potwierdzono odtwarzanie i pauzę w WebKit. Nie jest to potwierdzenie odtwarzania na fizycznym iPhonie. Testy funkcjonalne, zabezpieczeń, ograniczenia ruchu i 57 układów trzech silników przeszły. W normalnym profilu telefonu mediana LCP wyniosła 284 ms, CLS 0,00035, transfer około 882 kB łącznie z filmem. Pełny rygorystyczny test wydajności nie przeszedł limitu pojedynczego zadania 300 ms przy czterokrotnym spowolnieniu CPU: 669 ms. Kontrolnie poprzednia publiczna wersja bez filmu również przekroczyła ten sam limit (1314 ms) w tym środowisku. Limit pozostaje niezmieniony; nie raportujemy pełnego testu wydajności jako zaliczonego.
