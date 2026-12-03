# Testy jednostkowe z użyciem pytest

We wszystkich zadaniach do pisania i uruchamiania testów jednostkowych używaj biblioteki [`pytest`](https://docs.pytest.org/en/stable/contents.html).

## 1. Testowanie modułu `daty`

Moduł `daty`, dostępny w pliku [`daty.py`](/zestaw-08/daty.py), zawiera implementację funkcji umożliwiających sprawdzanie poprawności dat w kalendarzu gregoriańskim.

Moduł zawiera m\.in. następujące funkcje:

- `rok_przestepny(rok)` — sprawdza, czy zadany rok jest przestępny. Zasady wyznaczania lat przestępnych są następujące:

    - lata podzielne przez 4 są przestępne (np. 1996, 2004, 2024),
    - wyjątkiem są lata podzielne przez 100 — te nie są przestępne (np. 1800, 1900, 2100, 2900),
    - chyba że są również podzielne przez 400 — wtedy są przestępne (np. 2000, 2400).

- `ostatni_dzien(rok, miesiac)` — zwraca numer ostatniego dnia miesiąca (liczbę dni w miesiącu).

    **Przykłady użycia:**

    ```python-repl
    >>> ostatni_dzien(2003, 2)
    28
    >>> ostatni_dzien(2004, 2)
    29
    >>> ostatni_dzien(2004, 4)
    30
    >>> ostatni_dzien(2004, 3)
    31
    ```

- `poprawna_data(rok, miesiac, dzien)` — sprawdza, czy zadana data jest poprawna, przy założeniu, że poprawny rok musi być dodatni.

Przyjmij, że wszystkie argumenty tych funkcji są liczbami całkowitymi. W przypadku funkcji `rok_przestepny` i `ostatni_dzien` zakładamy dodatkowo, że przekazywany rok jest poprawny, a w przypadku `ostatni_dzien` — że poprawny jest również numer miesiąca.

### 1.1. Przepisanie funkcji `rok_przestepny`

Przepisz funkcję `rok_przestepny` w taki sposób, żeby nie używała instrukcji `if` ani wyrażeń warunkowych, a jej wynik był obliczany za pomocą jednego wyrażenia logicznego (z użyciem operatorów `not`, `and` i `or` według potrzeb).

Zrób to w następujących krokach:

1. Napisz możliwie kompletny zestaw testów jednostkowych funkcji `rok_przestepny`, uwzględniający wszystkie przypadki wynikające z podanych wyżej zasad. Sprawdź, czy oryginalna implementacja przechodzi wszystkie testy.
2. Przepisz funkcję.
3. Uruchom ponownie ten sam zestaw testów. Jeżeli funkcja nie przechodzi wszystkich testów, poprawiaj jej implementację, aż wszystkie testy zakończą się pomyślnie.

### 1.2. Testowanie funkcji `ostatni_dzien` i `poprawna_data`

Napisz możliwie kompletny zestaw testów jednostkowych funkcji `ostatni_dzien` i `poprawna_data`. Pamiętaj szczególnie o przetestowaniu wartości brzegowych (np. pierwszego i ostatniego dnia miesiąca) oraz różnych szczególnych przypadków (np. lutego w roku przestępnym i nieprzestępnym).

W przypadku funkcji `poprawna_data` pamiętaj o przetestowaniu zarówno poprawnych, jak i błędnych dat.

## 2. Dobór formy rzeczownika do liczebnika

Napisz funkcję `forma_dla_liczebnika`, która dobiera formę rzeczownika dopasowaną do zadanego liczebnika.

Funkcja przyjmuje cztery argumenty:

- nieujemną liczbę całkowitą;
- mianownik liczby pojedynczej (np. `"złoty"`, `"książka"`);
- mianownik liczby mnogiej (np. `"złote"`, `"książki"`);
- dopełniacz liczby mnogiej (np. `"złotych"`, `"książek"`).

Trzy ostatnie argumenty są napisami zawierającymi odpowiednie formy rzeczownika. Funkcja zwraca jeden z tych trzech napisów, tak żeby razem z liczbą zapisaną cyframi tworzył poprawne wyrażenie, np.:

- `"0 złotych"`, `"0 książek"`,
- `"1 złoty"`, `"1 książka"`,
- `"2 złote"`, `"2 książki"`,
- `"234121 złotych"`, `"234121 książek"`,
- `"23423474 złote"`, `"23423474 książki"`,
- `"56713 złotych"`, `"56713 książek"`.

W tym zadaniu ograniczamy się do wyrażeń w mianowniku i rzeczowników, które łączą się z liczebnikami według takich samych zasad jak rzeczowniki w powyższych przykładach.

Funkcja zgłasza wyjątek:

- `TypeError` — jeżeli pierwszy argument ma typ inny niż `int`,
- `ValueError` — jeżeli pierwszy argument jest ujemną liczbą całkowitą.

**Przykłady użycia:**

```python-repl
>>> forma_dla_liczebnika(0, 'złoty', 'złote', 'złotych')
'złotych'
>>> forma_dla_liczebnika(1, 'złoty', 'złote', 'złotych')
'złoty'
>>> forma_dla_liczebnika(2, 'złoty', 'złote', 'złotych')
'złote'
>>> forma_dla_liczebnika(234121, 'złoty', 'złote', 'złotych')
'złotych'
>>> forma_dla_liczebnika(23423474, 'złoty', 'złote', 'złotych')
'złote'
>>> forma_dla_liczebnika(56713, 'złoty', 'złote', 'złotych')
'złotych'

>>> forma_dla_liczebnika(45.3, 'złoty', 'złote', 'złotych')
Traceback (most recent call last):
    ...
TypeError: ...

>>> forma_dla_liczebnika(-4, 'złoty', 'złote', 'złotych')
Traceback (most recent call last):
    ...
ValueError: ...
```

### Proces pisania funkcji — TDD (Test-driven development)

W tym zadaniu zastosuj uproszczone podejście oparte na [TDD (*Test-driven development*)](https://pl.wikipedia.org/wiki/Test-driven_development), polegające na napisaniu testów przed właściwą implementacją funkcji.

1. Napisz tzw. „zaślepkę” funkcji, czyli funkcję mającą odpowiednie parametry, ale jeszcze bez właściwej implementacji, np.:

    ```python
    def forma_dla_liczebnika(liczba, mianownik_lp, mianownik_lm, dopelniacz_lm):
        pass
    ```

2. Zaprojektuj i napisz możliwie kompletny zestaw testów jednostkowych, uwzględniający różne szczególne przypadki, w tym zgłaszanie wyjątków.
3. Uruchom testy i sprawdź ich wyniki. Na tym etapie funkcja nie powinna przechodzić żadnego z testów sprawdzających opisane zachowanie.
4. Stopniowo uzupełniaj implementację funkcji tak, żeby przechodziła coraz więcej testów. Uruchamiaj testy po kolejnych zmianach.
5. Gdy funkcja przejdzie wszystkie testy, zastanów się, czy uważasz ją już za gotową. Jeżeli mimo pomyślnego wyniku wszystkich testów widzisz jeszcze jakieś problemy z funkcją, uzupełnij zestaw testów, a następnie popraw implementację.

**Wskazówka:** Rozważ użycie dekoratora [`@pytest.mark.parametrize`](https://docs.pytest.org/en/stable/how-to/parametrize.html#pytest-mark-parametrize), żeby uniknąć wielokrotnego pisania niemal identycznych testów różniących się wyłącznie użytymi wartościami danych.

## 3. Testowanie modułu `prostokaty`

Moduł `prostokaty`, dostępny w pliku [`prostokaty.py`](/zestaw-08/prostokaty.py), zawiera implementację trzech funkcji do wykonywania podstawowych obliczeń na prostokątach. Napisz zestaw testów dla tych funkcji.

### Opis modułu `prostokaty`

Funkcje przyjmują jako argumenty długości boków prostokąta — liczby całkowite lub skończone liczby zmiennoprzecinkowe. Wszystkie trzy funkcje zgłaszają wyjątek `ValueError`, jeżeli przynajmniej jedna z długości jest niedodatnia.

**Funkcja `pole(a, b)`** — zwraca pole prostokąta o bokach długości `a` i `b`.

```python-repl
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
```

**Funkcja `obwod(a, b)`** — zwraca obwód prostokąta o bokach długości `a` i `b`.

```python-repl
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
```

**Funkcja `kwadrat(a, b)`** — sprawdza, czy prostokąt o bokach długości `a` i `b` jest kwadratem.

Przy porównywaniu długości boków funkcja używa [`math.isclose`](https://docs.python.org/3/library/math.html#math.isclose) z domyślnymi wartościami tolerancji, co pozwala uwzględnić niewielkie różnice wynikające np. z niedokładności reprezentacji i obliczeń zmiennoprzecinkowych.

```python-repl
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
```

### 3.1. Testy podstawowe

Napisz oddzielny test dla **każdego** przykładu użycia podanego w opisie modułu `prostokaty`, w tym dla przykładów, w których funkcje zgłaszają wyjątki.

- Do testowania zgłaszanych wyjątków użyj [`pytest.raises`](https://docs.pytest.org/en/stable/how-to/assert.html#assertions-about-expected-exceptions).
- Do porównywania wyników obliczeń zmiennoprzecinkowych z oczekiwanymi wartościami użyj [`pytest.approx`](https://docs.pytest.org/en/stable/reference/reference.html#pytest-approx), np. `assert wynik == pytest.approx(oczekiwany_wynik)` zamiast `assert wynik == oczekiwany_wynik`. Jako oczekiwany wynik podawaj wartość wynikającą z obliczeń matematycznych (np. `0.02` dla pola prostokąta o bokach `0.1` i `0.2`).

### 3.2. Sparametryzowane testy poprawnych danych

Napisz sparametryzowane testy, wykorzystując dekorator [`@pytest.mark.parametrize`](https://docs.pytest.org/en/stable/how-to/parametrize.html#pytest-mark-parametrize).

Dla każdej z funkcji `pole` i `obwod` napisz dwa osobne sparametryzowane testy — jeden dla argumentów całkowitych, a drugi dla zmiennoprzecinkowych. Użyj danych z poniższych tabel.

**Argumenty całkowite**

| Argumenty (`a`, `b`) | Oczekiwany wynik `pole` | Oczekiwany wynik `obwod` |
| --- | ---: | ---: |
| `(1, 2)` | `2` | `6` |
| `(2, 3)` | `6` | `10` |
| `(100, 1)` | `100` | `202` |
| `(234456, 234544)` | `54990248064` | `938000` |
| `(3, 400123)` | `1200369` | `800252` |

**Argumenty zmiennoprzecinkowe**

| Argumenty (`a`, `b`) | Oczekiwany wynik `pole` | Oczekiwany wynik `obwod` |
| --- | ---: | ---: |
| `(0.01, 0.02)` | `0.0002` | `0.06` |
| `(0.2, 0.3)` | `0.06` | `1.0` |
| `(1.0, 0.01)` | `0.01` | `2.02` |
| `(234.456, 2345.44)` | `549902.48064` | `5159.792` |
| `(0.0003, 400.123)` | `0.1200369` | `800.2466` |

Dla funkcji `kwadrat` napisz dwa osobne sparametryzowane testy:

- dla danych, dla których oczekiwanym wynikiem jest `True`:
    - `(5, 5)`,
    - `(1234, 1234)`,
    - `(0.1 + 0.2, 0.3)`,
    - `(12345.67, 12345.67)`;
- dla danych, dla których oczekiwanym wynikiem jest `False`:
    - `(5, 4)`,
    - `(100000, 100001)`,
    - `(0.123, 0.0123)`,
    - `(0.9999, 1.9)`.

### 3.3. Sparametryzowane testy błędnych danych

Dla każdej z trzech funkcji modułu napisz osobny sparametryzowany test sprawdzający, czy w przypadku błędnych danych funkcja zgłasza wyjątek `ValueError`.

Parametry każdego testu powinny obejmować wszystkie następujące przypadki:

| Pierwszy argument | Drugi argument | Przykładowe argumenty |
| --- | --- | --- |
| ujemny | ujemny | `(-1, -1)` |
| ujemny | zero | `(-1, 0)` |
| ujemny | dodatni | `(-1, 5)` |
| zero | ujemny | `(0, -1)` |
| zero | zero | `(0, 0)` |
| zero | dodatni | `(0, 5)` |
| dodatni | ujemny | `(5, -1)` |
| dodatni | zero | `(5, 0)` |

## 4. Klasa `Zegar`

Klasa `Zegar` reprezentuje zegar 24-godzinny (godziny, minuty i sekundy). Obiekt tej klasy może również reprezentować odstęp czasowy krótszy niż 24 godziny.

W pliku [`zegar.py`](/zestaw-08/zegar.py) znajduje się przykładowa implementacja tej klasy (niekompletna i zawierająca błędy), a w pliku [`test_zegar.py`](/zestaw-08/test_zegar.py) — przykładowe testy jednostkowe.

### Opis oczekiwanego działania klasy

**Konstruktor i pola**

Konstruktor klasy ma trzy parametry: `godzina`, `minuta` i `sekunda` (ostatni z domyślną wartością równą zero). Wartości tych parametrów są po skonstruowaniu przechowywane w tak samo nazwanych polach.

```python-repl
>>> z = Zegar(12, 15, 30)
>>> z.godzina
12
>>> z.minuta
15
>>> z.sekunda
30
>>> z = Zegar(12, 15)
>>> z.sekunda
0
```

Wszystkie trzy argumenty muszą mieć typ `int`. Godzina musi należeć do zakresu 0–23, a minuta i sekunda do zakresu 0–59. Przekazanie argumentu niewłaściwego typu powoduje zgłoszenie wyjątku `TypeError`, a przekazanie liczby całkowitej spoza odpowiedniego zakresu — wyjątku `ValueError`.

```python-repl
>>> z = Zegar(22.0, 30)
Traceback (most recent call last):
    ...
TypeError: godzina musi być typu int
>>> z = Zegar(22, 30, "45")
Traceback (most recent call last):
    ...
TypeError: sekunda musi być typu int
>>> z = Zegar(-1, 3, 4)
Traceback (most recent call last):
    ...
ValueError: godzina spoza zakresu 0-23
>>> z = Zegar(3, 60)
Traceback (most recent call last):
    ...
ValueError: minuta spoza zakresu 0-59
```

Treść komunikatów wyjątków jest przykładowa.

**Konwersja na napis i porównywanie**

Konwersja obiektu typu `Zegar` na napis (metoda `__str__`) powinna zwracać godzinę, minutę i sekundę oddzielone dwukropkami. Każda z tych wartości jest zapisana za pomocą dwóch cyfr (z ewentualnym wiodącym zerem).

```python-repl
>>> print(Zegar(12, 30, 55))
12:30:55
>>> print(Zegar(3, 4, 5))
03:04:05
```

Klasa ma również następujące metody specjalne:

- `__repr__` — zwraca tekstową reprezentację obiektu w postaci wywołania konstruktora z trzema argumentami;
- `__eq__` — sprawdza, czy dwa obiekty typu `Zegar` mają takie same wartości godzin, minut i sekund.

```python-repl
>>> z = Zegar(3, 4)
>>> z
Zegar(3, 4, 0)
>>> z == Zegar(3, 4, 0)
True
>>> z == Zegar(3, 4, 10)
False
```

**Przestawienie zegara o sekundę — metoda `tik()`**

Metoda `tik()` służy do przestawienia zegara o sekundę do przodu, zmieniając stan bieżącego obiektu. Po godzinie 23:59:59 następuje godzina 00:00:00.

```python-repl
>>> z = Zegar(11, 30, 58)
>>> z.tik()
>>> z
Zegar(11, 30, 59)
>>> z.tik()
>>> z
Zegar(11, 31, 0)
>>> z = Zegar(12, 59, 59)
>>> z.tik()
>>> z
Zegar(13, 0, 0)
>>> z = Zegar(23, 59, 59)
>>> z.tik()
>>> z
Zegar(0, 0, 0)
```

**Dodawanie**

Obiekty typu `Zegar` można do siebie dodawać (metoda `__add__`). Wynikiem dodawania jest nowy obiekt reprezentujący godzinę otrzymaną przez przesunięcie godziny wskazywanej przez pierwszy zegar o odstęp czasowy reprezentowany przez drugi obiekt. W przypadku przekroczenia północy wynik oznacza godzinę następnej doby. Dodawanie nie zmienia żadnego z dodawanych obiektów.

```python-repl
>>> z1 = Zegar(10, 20, 30)
>>> z2 = Zegar(5, 6, 7)
>>> w = z1 + z2
>>> w
Zegar(15, 26, 37)
>>> z1 + w
Zegar(1, 47, 7)
```

### 4.1. Uzupełnienie zestawu testów i poprawienie implementacji

Implementacja klasy `Zegar` z pliku `zegar.py` przechodzi wszystkie testy z pliku `test_zegar.py`.

1. Uruchom dostarczone testy i sprawdź, czy wszystkie przechodzą.
2. Uzupełnij zestaw testów tak, żeby sprawdzał wszystkie zachowania klasy pokazane w powyższych przykładach oraz pozostałe istotne przypadki wynikające z opisu, w szczególności wartości brzegowe i zgłaszanie wyjątków. Zwróć uwagę, żeby testowanie poszczególnych metod nie zależało niepotrzebnie od poprawności innych metod (np. od poprawności `__eq__`).
3. Uruchom ponownie testy i sprawdź, których z nich implementacja nie przechodzi.
4. Popraw implementację klasy tak, żeby przechodziła wszystkie testy, zarówno dostarczone wcześniej, jak i napisane przez Ciebie.

### 4.2. Zastąpienie pól właściwościami do odczytu

Zmień implementację klasy, zastępując pola `godzina`, `minuta` i `sekunda` właściwościami do odczytu (bez metod ustawiających wartości). Odczyt ich wartości ma nadal działać tak jak dotychczas, natomiast próba przypisania do którejkolwiek z właściwości powinna powodować zgłoszenie wyjątku `AttributeError`.

```python-repl
>>> z = Zegar(3, 4, 5)
>>> z.godzina = 4
Traceback (most recent call last):
    ...
AttributeError: ...
>>> z.minuta = 5
Traceback (most recent call last):
    ...
AttributeError: ...
>>> z.sekunda = 6
Traceback (most recent call last):
    ...
AttributeError: ...
```

Zmianę wykonaj w następujących krokach:

1. Dodaj testy sprawdzające, czy próba przypisania wartości do każdej z trzech właściwości powoduje zgłoszenie wyjątku `AttributeError`.
2. Uruchom testy i sprawdź, czy nowe testy kończą się niepowodzeniem.
3. Zastąp pola właściwościami do odczytu. W razie potrzeby dostosuj implementację pozostałych metod klasy i ponownie uruchom testy. Wszystkie testy powinny teraz przechodzić.

### 4.3. Zmiana wewnętrznej reprezentacji danych

Mając gotowy zestaw testów, spróbuj zmienić implementację klasy `Zegar` tak, żeby czas był przechowywany w jednym polu jako całkowita liczba sekund od godziny 00:00:00.

Mimo zmiany wewnętrznej reprezentacji sposób działania klasy nie powinien się zmienić. Klasa ma nadal przechodzić wszystkie testy, bez wprowadzania jakichkolwiek zmian w samych testach.

## 5. Testy różnych klas

Zaprojektuj i napisz zestawy testów jednostkowych do następujących klas:

- klasa `Cena` z zestawu „[Ceny, towary i filtry — argumenty nazwane oraz kopie](/cena-towar-filtry)”,
- klasa `Temperatura` z zestawu „[Właściwości i walidacja: temperatura](/temperatura)”.
