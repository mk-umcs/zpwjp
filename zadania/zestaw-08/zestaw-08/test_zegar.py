import pytest

from zegar import Zegar


def test_init():
    z = Zegar(12, 15, 30)
    assert z.godzina == 12
    assert z.minuta == 15
    assert z.sekunda == 30


def test_str():
    assert str(Zegar(12, 30, 55)) == "12:30:55"


def test_tik():
    z = Zegar(11, 30, 58)
    z.tik()
    assert z.godzina == 11
    assert z.minuta == 30
    assert z.sekunda == 59


def test_tik_zmiana_godziny():
    z = Zegar(12, 59, 59)
    z.tik()
    assert z.godzina == 13
    assert z.minuta == 0
    assert z.sekunda == 0


def test_add():
    z1 = Zegar(10, 20, 30)
    z2 = Zegar(5, 6, 7)
    w = z1 + z2
    assert w.godzina == 15
    assert w.minuta == 26
    assert w.sekunda == 37


# Uruchomienie testów za pomocą pytest
if __name__ == "__main__":
    pytest.main()