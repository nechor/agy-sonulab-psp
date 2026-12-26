# Dokumentacja Projektu Sonulab StompStation PRO

Witaj w repozytorium wiedzy i analiz dla urządzenia **Sonulab StompStation PRO**. Znajdziesz tutaj zebraną i ustrukturyzowaną dokumentację ułatwiającą codzienną pracę z urządzeniem, konfigurację presetów oraz rozwiązywanie problemów.

## Spis Dokumentów

* ### 📄 [Oficjalna Instrukcja Obsługi StompStation PRO (manual.pdf)](file:///c:/Users/dariu/agy/agy-sonulab/manual.pdf)
  Kompletny, 70-stronicowy oficjalny podręcznik użytkownika w języku angielskim dla najnowszych wersji oprogramowania (firmware v1.4–v2.0+). Zawiera opisy:
  * **Dynamic Chain:** Łańcuch do 16 bloków z możliwością dodawania, usuwania i zmiany kolejności efektów.
  * **Nowe bloki DSP:** Dual Voice Pitch Harmonizer, Vintage Flanger, Vintage Chorus, Plate Reverb, Pickup Sim.
  * **60 presetów w 20 bankach:** Pełne mapowanie MIDI Program Change (PC 0 do PC 59).
  * **Rozszerzone sterowanie MIDI:** Tabela stałych kodów CC (CC 1–22, w tym CC 14 Wah, CC 15 EQ, CC 16 Pitch, CC 21/22 Preset Up/Down) oraz 3 kontrolery użytkownika (CC 32–127).
  * **Kalibracja Ekspresji:** Dedykowany moduł kalibracji pedału ekspresji w menu *System Settings → Ctrl*.
  * **Diagnostyka i zasilanie:** Ochrona Low Power oraz diagnostyka pętli masy i złączy TRS Type A.

* ### 📄 [Lista Impulsów IR (Impulse Responses)](file:///c:/Users/dariu/agy/agy-sonulab/lista_ir.md)
  Spis fabrycznych i zaimportowanych impulsów głośnikowych (IR) w urządzeniu (22 pozycje). Zawiera nazwy i krótkie opisy ułatwiające orientację w dostępnych brzmieniach kolumn (np. British Cab, Daemon Cab, Bogner, Mesa, Fender).

* ### 📄 [Lista Wzmacniaczy (Profile NAM)](file:///c:/Users/dariu/agy/agy-sonulab/lista_wzmacniaczy.md)
  Analiza i identyfikacja 24 profili wzmacniaczy widocznych w urządzeniu:
  * Odszyfrowanie nazw handlowych i skrótów na oryginalne modele (np. Marshall, Fender, Vox, Mesa Boogie, Soldano, Diezel, ENGL, Hiwatt).
  * Klasyfikacja profili na wersje **[RIG / CAB]** (zawierające gotową symulację kolumny i mikrofonu) oraz **[AMP ONLY]** (czysty sygnał z samej głowy wzmacniacza, wymagający użycia bloku IR).

* ### 🛠️ [Skrypt Pobierania NAM A2 (download_nam.py)](file:///c:/Users/dariu/agy/agy-sonulab/download_nam.py)
  Narzędzie CLI w języku Python ułatwiające wyszukiwanie, sprawdzanie metadanych (pobrania, polubienia) i pobieranie modeli NAM A2 z portalu TONE3000.com. Obsługuje automatyczne stronicowanie API (zawsze pobiera kompletną paczkę modeli ze wszystkich stron dla danego Tone ID).


* ### 🤖 Skille Agenta (w folderze [.agents/skills](file:///c:/Users/dariu/agy/agy-sonulab/.agents/skills)):
  * **[stompstation-manual](file:///c:/Users/dariu/agy/agy-sonulab/.agents/skills/stompstation-manual/SKILL.md):** Dedykowany skill i indeks do przeszukiwania oficjalnego podręcznika `manual.pdf` (tabela CC 1–22, nawigacja, kalibracja, bloki DSP, skrypt pomocniczy do odczytu stron).
  * **[new-nam](file:///c:/Users/dariu/agy/agy-sonulab/.agents/skills/new-nam/SKILL.md):** Skryptujący organizator plików w Pythonie. Skanuje pobrane pliki ZIP oraz pliki bezpośrednie w Downloads, segregując profile `.nam`, impulsy `.wav`/`.ir` oraz presety `.pst` (Sonulab) do odpowiednich folderów w `Documents\nam_ir\`.
  * **[tone3000-search](file:///c:/Users/dariu/agy/agy-sonulab/.agents/skills/tone3000-search/SKILL.md):** Odpytywanie portalu o metadane i statystyki brzmień.
  * **[tone3000-download](file:///c:/Users/dariu/agy/agy-sonulab/.agents/skills/tone3000-download/SKILL.md):** Automatyczne pobieranie plików `.nam` na podstawie zapytań lub ID.

---

## Szybka Ściągawka (Fizyczna Nawigacja)

* **Wejście do edycji efektów (Edit Mode):** Wciśnij krótko pokrętło **BROWSE/VOLUME**.
* **Wejście do ustawień globalnych (Setup):** Przytrzymaj pokrętło **BROWSE/VOLUME**.
* **Włączenie Tunera:** Przytrzymaj przełącznik nożny **C**.
* **Zmiana banku w górę:** Kliknij jednocześnie przełączniki **B + C**.
* **Zmiana banku w dół:** Kliknij jednocześnie przełączniki **A + B**.
