def dodaj(a, b):
    return a + b


def podziel(a, b):
    if b == 0:
        raise ValueError("Nie dzielimy przez zero")
    return a / b


def srednia(liczby):
    if not liczby:
        raise ValueError("Pusta lista")
    return sum(liczby) / len(liczby)
