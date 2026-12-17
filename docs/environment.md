# Srodowisko projektu LabRent

## 1. Narzedzia (zadanie 1)

| Narzedzie | Wersja | Polecenie |
|---|---|---|
| system operacyjny | Windows | system / PowerShell |
| git | 2.55.0.windows.2 | git --version |
| Python | 3.14.6 | py --version |
| uv | 0.11.26 | uv --version |

## 2. Eksperyment venv + pip (zadanie 2)

- sys.executable przed aktywacja: C:\Users\ikuly\AppData\Local\Python\pythoncore-3.14-64\python.exe
- sys.executable w .venv: C:\Users\ikuly\AppData\Local\Temp\eksperyment-venv\.venv\Scripts\python.exe
- pip list po instalacji pytest: pytest 9.2.0 (wraz z zaleznosciami)
- import pytest poza .venv: brak dostepu z poziomu globalnego interpretera

Odpowiedzi:
- (a) Zmienila sie sciezka do interpretera na python.exe wewnatrz .venv, poniewaz srodowisko wirtualne ma wlasny interpreter i izoluje pakiety.
- (b) pytest lezy fizycznie w katalogu pakietow srodowiska .venv (Lib\site-packages), a nie w globalnym Pythonie.
- (c) uv sync automatyzuje tworzenie srodowiska, instalacje zaleznosci z uv.lock oraz instalacje pakietu bez recznego venv i pip install.

## 3. Klasyfikacja zaleznosci (zadanie 9)

| Element | Typ | Uzasadnienie |
|---|---|---|
| json | standardowa | Modul biblioteki standardowej Pythona. |
| pathlib | standardowa | Modul biblioteki standardowej Pythona. |
| argparse | standardowa | Modul biblioteki standardowej Pythona. |
| pytest | deweloperska | Potrzebny do testow podczas rozwoju, nie jest wymagany do dzialania aplikacji. |
| uv | narzedzie | Narzedzie CLI do zarzadzania srodowiskiem i zaleznosciami. |
| hatchling | narzedzie | Backend budujacy pakiet w [build-system], a nie zaleznosc uruchomieniowa. |

## 4. Odtworzenie przez druga osobe (zadanie 10)

- Osoba odtwarzajaca:
- System / Python / uv:
- Polecenia i wynik: git clone --branch chore/project-structure ..., uv sync, uv run pytest, uv run labrent
- Problemy i poprawki w repozytorium (jesli byly):
- Podpis: