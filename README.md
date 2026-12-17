# LabRent

Uczelniana wypoyczalnia sprztu - szkielet projektu (src layout + uv).

## Wymagania i instalacja uv

- Python >=3.11
- git
- uv - instalacja wedlug oficjalnej dokumentacji: https://docs.astral.sh/uv/

## Odtworzenie srodowiska, testy i uruchomienie

- uv sync
- uv run pytest
- uv run labrent
- uv run python -m labrent

Reczna aktywacja srodowiska wirtualnego ani globalna instalacja zaleznosci nie sa wymagane - polecenia uruchamiane przez uv run korzystaja ze srodowiska zarzadzanego przez uv.

## Struktura katalogow

- src/labrent/ - pakiet aplikacji (__init__.py, models.py, cli.py, __main__.py)
- tests/ - testy automatyczne (__init__.py, test_smoke.py)
- docs/ - dokumentacja projektu i opis srodowiska (environment.md)
- pyproject.toml, uv.lock, .python-version - konfiguracja projektu, zablokowane wersje zaleznosci oraz wersja Pythona