import pytest

from kalkulator import dodaj, podziel, srednia


def test_dodaj():
    assert dodaj(2, 3) == 5


def test_podziel():
    assert podziel(10, 4) == 2.5


def test_podziel_przez_zero():
    with pytest.raises(ValueError):
        podziel(1, 0)


def test_srednia():
    assert srednia([1, 2, 3]) == 2


def test_srednia_pusta_lista():
    with pytest.raises(ValueError):
        srednia([])
