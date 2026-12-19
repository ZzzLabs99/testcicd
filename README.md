# CI/CD dla testów w Pythonie – demo

Mały projekt do pokazania GitHub Actions: testy w pipeline, cache zależności,
matrix build, równoległość, quality gates i publikacja raportów.

- `kalkulator.py` – kod
- `tests/` – testy (pytest)
- `etapy/` – kolejne wersje workflow
- `dodatki/` – pliki dodawane w trakcie zajęć

Lokalnie:

```bash
pip install -r requirements.txt
ruff check .
pytest -v
```
