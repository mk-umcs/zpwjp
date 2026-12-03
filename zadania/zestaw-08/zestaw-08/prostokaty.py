"""Moduł implementuje podstawowe obliczenia na prostokątach.

Przykłady użycia:

    >>> pole(3, 4)
    12
    >>> pole(1.1, 2.5)
    2.75
    >>> pole(0.1, 0.2)
    0.020000000000000004
    >>> pole(3, -3)
    Traceback (most recent call last):
        ...
    ValueError: Boki muszą być dodatnie.

    >>> obwod(3, 4)
    14
    >>> obwod(1.1, 2.5)
    7.2
    >>> obwod(0.1, 0.2)
    0.6000000000000001
    >>> obwod(5, 0)
    Traceback (most recent call last):
        ...
    ValueError: Boki muszą być dodatnie.

    >>> kwadrat(5, 5)
    True
    >>> kwadrat(3.5123, 3.5124)
    False
    >>> kwadrat(0.1 + 0.2, 0.3)
    True
    >>> kwadrat(0.0, 0.0)
    Traceback (most recent call last):
        ...
    ValueError: Boki muszą być dodatnie.
"""
import math


def pole(a, b):
    """Zwraca pole prostokąta o bokach a i b."""

    if a <= 0.0 or b <= 0.0:
        raise ValueError("Boki muszą być dodatnie.")

    return a * b


def obwod(a, b):
    """Zwraca obwód prostokąta o bokach a i b."""

    if a <= 0.0 or b <= 0.0:
        raise ValueError("Boki muszą być dodatnie.")

    return 2 * (a + b)


def kwadrat(a, b):
    """Zwraca informację, czy prostokąt o bokach a i b jest kwadratem.
    
    Uwaga: operator '==' porównuje wartości typu float bez uwzględniania
    tolerancji. Wyniki porównań mogą być w związku z tym czasem nieoczywiste.
    Np. wartości 1/10, 2/10 i 3/10 nie da się dokładnie zapisać w binarnej
    reprezentacji zmiennoprzecinkowej. Literały zmiennoprzecinkowe 0.1, 0.2 i
    0.3 mają w związku z tym wartości przybliżone. W dodatku suma przybliżeń 0.1
    i 0.2 ma wartość inną niż przybliżenie 0.3. Efekt tego jest taki:

    >>> 0.1 + 0.2 == 0.3
    False

    W związku z tym implementacja używa funkcji math.isclose, która uwzględnia
    tego typu różnice między przybliżonymi wartościami, porównując je
    z określoną tolerancją:

    >>> math.isclose(0.1 + 0.2, 0.3)
    True
    """

    if a <= 0 or b <= 0:
        raise ValueError("Boki muszą być dodatnie.")

    return math.isclose(a, b)


def przyklad():
    a, b = 3, 4
    print(f"prostokąt {a} x {b}:")
    print("  pole:", pole(a, b))
    print("  obwód:", obwod(a, b))
    if kwadrat(a, b):
        print("  Prostokąt jest kwadratem.")
    else:
        print("  Prostokąt nie jest kwadratem.")


if __name__ == "__main__":
    przyklad()
