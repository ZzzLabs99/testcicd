import pytest

from kalkulator import ocena


@pytest.mark.parametrize(
    ("punkty", "wynik"),
    [(95, 5), (80, 4), (60, 3), (10, 2)],
)
def test_ocena(punkty, wynik):
    assert ocena(punkty) == wynik


@pytest.mark.parametrize("punkty", [-1, 101])
def test_ocena_poza_zakresem(punkty):
    with pytest.raises(ValueError):
        ocena(punkty)
