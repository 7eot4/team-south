# Film z drona w pierwszej sekcji

Zakres testu WebKit: potwierdzono start odtwarzania i pauzę z publicznej strony; długi test pełnego cyklu oraz sztuczne przewijanie zawieszały automatyzację Windows WebKit, więc nie stanowią zaliczonego sprawdzenia pętli w tym silniku. Zmianę cyklu pętli potwierdzono w Edge i Firefox. Fizyczny iPhone pozostaje niesprawdzony.

Materiał pochodzi z filmu już używanego na stronie TEAM SOUTH:
https://teamsouth.pl/_/mediaLibrary/4655816_Digger_Soil_Land_1280x720-lw4qpnv2.mp4

Odczyt i przygotowanie: 11.12.2026. Film oryginalny ma 24,39 s, rozdzielczość 1280 × 720 i rozmiar 15 718 592 B. Jest to materiał z pierwotnej strony; nie przedstawiamy go jako dodatkowo potwierdzonej realizacji firmy.

W katalogu `dist/assets` są dwie wersje H.264/MP4 bez dźwięku, z odcieniami szarości i układem MP4 umożliwiającym rozpoczęcie odtwarzania przed pobraniem całego pliku:

- `hero-drone.mp4`: 1280 × 720, 20 kl./s, 1 610 480 B.
- `hero-drone-mobile.mp4`: 720 × 406, 20 kl./s, 586 792 B.
- `hero-drone-poster.webp`: nieruchomy pierwszy kadr, 960 × 540, 73 498 B.

Normalny build nie wymaga FFmpeg. Przygotowane pliki są wersjonowane. Oryginał i narzędzia robocze pozostają w ignorowanym `.local/video/`. Materiał skompresowano FFmpeg z pakietu `imageio-ffmpeg` pobranego z PyPI, bez instalowania go jako zależności produkcyjnej. Zachowano pełną długość oryginalnego filmu. Przykładowe ustawienia: H.264 `yuv420p`, 20 kl./s, bez audio i metadanych; docelowo 550 kbit/s dla dużej wersji i 200 kbit/s dla małej, `+faststart`.

Wideo wypełnia tło całej sekcji wejściowej. Ciemna warstwa pod tekstem stabilizuje kontrast również na jasnych kadrach. Na ekranach do 800 px wybierany jest tylko mniejszy plik. Odtwarzanie rusza po pierwszym wyświetleniu strony, bez dźwięku i w pętli. Przycisk pozwala zatrzymać i wznowić film. Wyjście poza sekcję lub ukrycie karty zatrzymuje odtwarzanie; ręczne zatrzymanie jest respektowane przy powrocie.

Przy systemowym ograniczeniu ruchu albo włączonym oszczędzaniu danych źródło MP4 nie jest automatycznie pobierane. Użytkownik może świadomie uruchomić film przyciskiem. Przy braku JavaScript, zablokowanym odtwarzaniu lub błędzie pliku pozostaje nieruchome tło i działające odnośniki. Film jest dekoracyjny, wyłączony z drzewa dostępności; przycisk ma własną etykietę i obsługę klawiatury.

Polityka CSP dopuszcza multimedia wyłącznie z własnej domeny (`media-src 'self'`). Nie dodano zewnętrznego odtwarzacza, śledzenia ani żądań do pierwotnej witryny podczas wizyty.

Budżet materiału: duży film do 2 MB, mały do 800 kB, pierwszy kadr do 100 kB. W pomiarze pierwszego ekranu zwykłe zasoby pozostają mierzone oddzielnie od świadomie dodanego strumienia wideo; czas pojawienia się głównej treści i stabilność układu nadal podlegają dotychczasowym limitom. Odtwarzanie, pętla, zatrzymanie, tryby ograniczone i awaria pliku są sprawdzane w `tests/video_check.py`.

Weryfikacja 11.12.2026: odtwarzanie i zapętlenie potwierdzone w Edge i Firefox. Lokalny serwer testowy w WebKit na Windows zgłasza MEDIA_ERR_SRC_NOT_SUPPORTED (kod 4); sprawdzono działające tło zastępcze. Z publicznego hostingu obsługującego żądania zakresowe dodatkowo potwierdzono odtwarzanie i pauzę w WebKit. Nie jest to potwierdzenie odtwarzania na fizycznym iPhonie. Testy funkcjonalne, zabezpieczeń, ograniczenia ruchu i 57 układów trzech silników przeszły. W normalnym profilu telefonu mediana LCP wyniosła 284 ms, CLS 0,00035, transfer około 882 kB łącznie z filmem. Pełny rygorystyczny test wydajności nie przeszedł limitu pojedynczego zadania 300 ms przy czterokrotnym spowolnieniu CPU: 669 ms. Kontrolnie poprzednia publiczna wersja bez filmu również przekroczyła ten sam limit (1314 ms) w tym środowisku. Limit pozostaje niezmieniony; nie raportujemy pełnego testu wydajności jako zaliczonego.
