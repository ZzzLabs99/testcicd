# Wklej na koniec kalkulator.py


def ocena(punkty):
    if punkty < 0 or punkty > 100:
        raise ValueError("Punkty spoza zakresu 0-100")
    if punkty >= 90:
        return 5
    if punkty >= 75:
        return 4
    if punkty >= 60:
        return 3
    return 2
