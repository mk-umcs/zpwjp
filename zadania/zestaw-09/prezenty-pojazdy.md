# Właściwości, metody statyczne i dziedziczenie: prezenty i pojazdy

## 1. Prezenty

Zadanie zainspirowane [zadaniem z 2 grudnia — Advent of Code 2015](https://adventofcode.com/2015/day/2).

Przed świętami trzeba zapakować prezenty. Potrzebne są do tego papier i wstążka. Każdy prezent znajduje się w prostopadłościennym pudełku, którego wymiary (szerokość, wysokość i długość) podane są w centymetrach.

- Ilość papieru potrzebnego do zapakowania prezentu jest równa polu powierzchni pudełka powiększonemu o pole najmniejszej ściany.

    Np. dla pudełka o wymiarach 2 cm × 3 cm × 4 cm potrzeba 2 × (6 cm&sup2; + 12 cm&sup2; + 8 cm&sup2;) + 6&sup2; = 58 cm&sup2; papieru.

- Ilość wstążki potrzebnej do przewiązania prezentu jest równa obwodowi ściany o najmniejszym obwodzie. Dodatkowo potrzebna jest wstążka na kokardę. Przyjmujemy, że długość wstążki na kokardę w centymetrach jest liczbowo równa objętości pudełka w centymetrach sześciennych.

    Np. dla pudełka o wymiarach 2 cm × 3 cm × 4 cm potrzeba 2 × (2 cm + 3 cm) = 10 cm wstążki na przewiązanie prezentu i 2 × 3 × 4 cm = 24 cm na kokardę, czyli łącznie 34 cm wstążki.

### 1.1. Klasa `Prezent`

Napisz klasę `Prezent` reprezentującą prezent. Konstruktor klasy przyjmuje cztery argumenty: nazwę (`nazwa`), szerokość (`szerokosc`), wysokość (`wysokosc`) i długość (`dlugosc`). Dwa ostatnie argumenty są opcjonalne:

- Jeżeli nie podano wysokości, to jest ona równa szerokości.
- Jeżeli nie podano długości, to jest ona równa wysokości (również wtedy, gdy wysokość została ustalona na podstawie szerokości).

Jeżeli podano tylko szerokość, pudełko jest sześcianem.

Nazwa musi być napisem, a wszystkie wymiary — dodatnimi liczbami całkowitymi. Konstruktor zgłasza wyjątek:

- `TypeError` — jeżeli którykolwiek z przekazanych argumentów ma niewłaściwy typ,
- `ValueError` — jeżeli którykolwiek wymiar nie jest dodatni.

**Pola**

Wartości argumentów konstruktora (z uwzględnieniem pominiętych wymiarów) są przechowywane w polach:

- `nazwa` — nazwa prezentu,
- `szerokosc` — szerokość w cm,
- `wysokosc` — wysokość w cm,
- `dlugosc` — długość w cm.

**Właściwości tylko do odczytu**

- `papier` — ilość papieru (w cm&sup2;) potrzebna do zapakowania prezentu,
- `wstazka` — ilość wstążki (w cm) potrzebna do przewiązania prezentu i zrobienia kokardy.

Wartości właściwości obliczane są na podstawie wymiarów prezentu zgodnie z podanymiu zasadami.

Zaimplementuj również metodę `__repr__` zwracającą tekstową reprezentację prezentu w postaci wywołania konstruktora z czterema argumentami (w kolejności: nazwa, szerokość, wysokość, długość).

**Przykłady użycia:**

```python-repl
>>> skarpety = Prezent("skarpety", 3, 4, 5)
>>> skarpety.nazwa
'skarpety'
>>> skarpety.szerokosc
3
>>> skarpety.wysokosc
4
>>> skarpety.dlugosc
5

>>> skarpety.papier
106
>>> skarpety.wstazka
74

>>> skarpety.papier = 10
Traceback (most recent call last):
    ...
AttributeError: ...
>>> skarpety.wstazka = 10
Traceback (most recent call last):
    ...
AttributeError: ...

>>> skarpety
Prezent('skarpety', 3, 4, 5)

>>> wazon = Prezent("wazon", 15, 40)
>>> wazon.dlugosc
40
>>> wazon
Prezent('wazon', 15, 40, 40)

>>> pilka = Prezent("piłka", 30)
>>> pilka.wysokosc
30
>>> pilka.dlugosc
30
>>> pilka
Prezent('piłka', 30, 30, 30)
```

### 1.2. Identyfikatory prezentów

Zmodyfikuj klasę `Prezent` tak, żeby każdy nowo utworzony prezent miał unikalny identyfikator przechowywany w polu `identyfikator`.

- Identyfikatory kolejnych poprawnie utworzonych obiektów są kolejnymi nieujemnymi liczbami całkowitymi (0, 1, 2, ...).
- Napisz metodę statyczną `z_id(identyfikator)`, która zwraca wcześniej utworzony obiekt prezentu o podanym identyfikatorze (nie jego kopię). Jeżeli nie ma prezentu o takim identyfikatorze, metoda zgłasza wyjątek `ValueError`.

Zastanów się, jak i gdzie przechowywać informacje potrzebne do nadawania kolejnych identyfikatorów i wyszukiwania prezentów. Przyjmij, że identyfikatory nie są później zmieniane przez bezpośrednie przypisanie do pola `identyfikator`.

Nie zmieniaj postaci tekstowej reprezentacji obiektu z poprzedniego podpunktu. Wywołanie konstruktora na podstawie tej reprezentacji tworzy teraz prezent o takich samych wymiarach i nazwie, ale z nowym identyfikatorem.

**Przykład użycia:**

```python-repl
>>> skarpety = Prezent("skarpety", 1, 2, 3)
>>> wazon = Prezent("wazon", 15, 40)
>>> skarpety.identyfikator
0
>>> wazon.identyfikator
1

>>> prezenty = [Prezent("piłka", 15), Prezent("kosz owoców", 40, 20, 25)]

>>> czekolada = Prezent("czekolada", 7, 1, 12)
>>> czekolada.identyfikator
4
>>> Prezent("kawa", 6, 14, 8).identyfikator
5
>>> kosz_owocow = Prezent.z_id(3)
>>> kosz_owocow.nazwa
'kosz owoców'
>>> kosz_owocow.identyfikator
3
>>> Prezent.z_id(2)
Prezent('piłka', 15, 15, 15)
>>> Prezent.z_id(0) is skarpety
True
>>> Prezent.z_id(100)
Traceback (most recent call last):
    ...
ValueError: ...
```

### 1.3. Klasa `PakowalniaPrezentow`

Napisz klasę `PakowalniaPrezentow(papier, wstazka)` reprezentującą pakowalnię prezentów dysponującą ograniczonymi zapasami papieru i wstążki. Argumenty konstruktora określają początkowe ilości dostępnego papieru (w cm²) i wstążki (w cm). Są to dodatnie liczby całkowite. Przekazanie wartości niedodatniej powoduje zgłoszenie wyjątku `ValueError`.

**Pola**

Oprócz informacji o aktualnym stanie zapasów obiekt przechowuje w polach:

- `opakowane_prezenty` — liczbę zapakowanych prezentów;
- `zuzyty_papier` — całkowitą ilość zużytego papieru (w cm²);
- `zuzyta_wstazka` — całkowitą ilość zużytej wstążki (w cm).

Początkowo wartości wszystkich trzech pól są równe zero.

**Metody**

- `opakuj_prezent(prezent)` — pakuje podany prezent (obiekt klasy `Prezent`), jeżeli wystarcza papieru i wstążki. Zmniejsza zapasy materiałów, aktualizuje trzy powyższe pola i zwraca krotkę zawierającą ilości papieru i wstążki zużytych do zapakowania tego prezentu (w tej kolejności).

    Jeżeli brakuje papieru, metoda zgłasza wyjątek `ValueError` z komunikatem `"Za mało papieru"`. Jeżeli papieru wystarcza, ale brakuje wstążki, metoda zgłasza wyjątek `ValueError` z komunikatem `"Za mało wstążki"`. Nieudana próba zapakowania prezentu nie zmienia ani zapasów, ani żadnego z liczników.

    Do określenia ilości potrzebnych materiałów użyj właściwości `papier` i `wstazka` obiektu prezentu.

- `dostawa_papieru(ilosc)` — zwiększa zapas papieru o podaną ilość (w cm²);
- `dostawa_wstazki(ilosc)` — zwiększa zapas wstążki o podaną ilość (w cm);
- `podsumowanie()` — zwraca krotkę `(opakowane_prezenty, zuzyty_papier, zuzyta_wstazka)`.

W obu metodach uzupełniających zapasy `ilosc` jest liczbą całkowitą. Jeżeli jest niedodatnia, metoda zgłasza wyjątek `ValueError`.

**Przykład użycia:**

```python-repl
>>> pakowalnia = PakowalniaPrezentow(2500, 3000)
>>> pakowalnia.opakuj_prezent(Prezent("piłka", 10))
(700, 1040)
>>> pakowalnia.opakuj_prezent(Prezent("piłka", 10))
(700, 1040)
>>> pakowalnia.opakuj_prezent(Prezent("piłka", 10))
Traceback (most recent call last):
    ...
ValueError: Za mało wstążki
>>> pakowalnia.dostawa_wstazki(1160)
>>> pakowalnia.opakuj_prezent(Prezent("piłka", 10))
(700, 1040)
>>> pakowalnia.opakuj_prezent(Prezent("piłka", 10))
Traceback (most recent call last):
    ...
ValueError: Za mało papieru
>>> pakowalnia.dostawa_papieru(1000)
>>> pakowalnia.opakuj_prezent(Prezent("piłka", 10))
(700, 1040)
>>> pakowalnia.podsumowanie()
(4, 2800, 4160)
```

### 1.4. Prezenty specjalne

Napisz trzy klasy dziedziczące (bezpośrednio lub pośrednio) po klasie `Prezent`. W każdej z nich zaimplementuj odpowiednio metodę `__repr__` (patrz przykłady użycia). Wykorzystaj implementację klasy bazowej tam, gdzie jest to możliwe, zamiast powielać obliczenia.

**Klasa `PrezentSpecjalny`**

Reprezentuje prezent, do którego zapakowania potrzeba dodatkowego papieru lub dodatkowej wstążki.

- Konstruktor ma dwa dodatkowe parametry: `dodatkowy_papier` (w cm²) i `dodatkowa_wstazka` (w cm). Wartości tych parametrów mogą być przekazywane wyłącznie jako argumenty nazwane. Domyślna wartość każdego z nich to zero.
- Klasa ma dwie właściwości do odczytu i zapisu: `dodatkowy_papier` i `dodatkowa_wstazka`. Umożliwiają one sprawdzenie i zmianę ilości potrzebnych dodatkowych materiałów. Przyjmij, że podawane dodatkowe ilości są nieujemnymi liczbami całkowitymi.
- Właściwości `papier` i `wstazka` uwzględniają dodatkowe zapotrzebowanie na materiały i nadal są tylko do odczytu.

**Klasa `PrezentZdobiony`**

Reprezentuje prezent, który ze względu na ozdoby wymaga zawsze 10 cm² dodatkowego papieru i 5 cm dodatkowej wstążki.

**Klasa `PrezentDelikatny`**

Reprezentuje prezent, który wymaga dodatkowej ochrony zapewnianej przez dwie warstwy papieru. Ilość potrzebnego papieru jest dwukrotnie większa niż w przypadku zwykłego prezentu. Ilość potrzebnej wstążki się nie zmienia.

Identyfikatory prezentów mają być unikalne niezależnie od tego, której z powyższych klas jest obiekt. Metoda `Prezent.z_id` ma umożliwiać wyszukiwanie również tych prezentów.

**Przykład użycia:**

```python-repl
>>> p = Prezent("pudełko", 2, 3, 4)
>>> p
Prezent('pudełko', 2, 3, 4)
>>> ps = PrezentSpecjalny("pudełko", 2, 3, 4, dodatkowy_papier=5, dodatkowa_wstazka=6)
>>> ps
PrezentSpecjalny('pudełko', 2, 3, 4, dodatkowy_papier=5, dodatkowa_wstazka=6)
>>> pz = PrezentZdobiony("pudełko", 2, 3, 4)
>>> pz
PrezentZdobiony('pudełko', 2, 3, 4)
>>> pd = PrezentDelikatny("pudełko", 2, 3, 4)
>>> pd
PrezentDelikatny('pudełko', 2, 3, 4)

>>> p.papier
58
>>> ps.papier
63
>>> pz.papier
68
>>> pd.papier
116

>>> p.wstazka
34
>>> ps.wstazka
40
>>> pz.wstazka
39
>>> pd.wstazka
34

>>> ps.dodatkowy_papier = 10
>>> ps.papier
68
```

### 1.5. Program

Napisz program wykorzystujący klasę `PakowalniaPrezentow` i wszystkie napisane klasy prezentów. Program wykonuje po kolei następujące czynności:

1. Tworzy listę prezentów zawierającą co najmniej po jednym obiekcie każdej z napisanych klas prezentów.
2. Tworzy pakowalnię (obiekt klasy `PakowalniaPrezentow`) z zadanymi zapasami papieru i wstążki.
3. Próbuje kolejno zapakować wszystkie prezenty z listy. Dla każdego prezentu wyświetla jego nazwę i informację o tym, czy udało się go zapakować. Zapamiętuje niezapakowane prezenty (np. w osobnej liście).

    **Uwaga:** Nieudana próba zapakowania jednego prezentu nie oznacza, że nie da się zapakować następnych. Mogą one wymagać mniej papieru lub wstążki.

4. Uzupełnia zapasy pakowalni o zadaną ilość papieru i wstążki.
5. Ponownie próbuje zapakować niezapakowane prezenty, również wyświetlając informację o wyniku każdej próby.
6. Wyświetla podsumowanie zawierające liczbę zapakowanych prezentów i ilości zużytych materiałów.

Program powinien używać metod klasy `PakowalniaPrezentow` bez powielania zaimplementowanych w niej operacji. Sprawdź, czy klasa `PakowalniaPrezentow` współpracuje ze wszystkimi klasami prezentów bez konieczności modyfikowania jej implementacji.

**Przykładowe dane:**

```python
prezenty = [
    Prezent("pudełko", 2, 3, 4),
    PrezentSpecjalny("kiełbasa", 3, 3, 30, dodatkowy_papier=50),
    Prezent("lampa", 15, 10),
    PrezentZdobiony("kolczyki", 3),
    PrezentDelikatny("płyta", 2, 20),
    Prezent("pierścionek", 2, 2, 2),
]
pakowalnia = PakowalniaPrezentow(500, 200)
```

Jeżeli po pierwszej próbie zapakowania wszystkich prezentów uzupełnimy zapasy o 500 cm² papieru i 200 cm wstążki, wynik działania programu może wyglądać tak:

```text
pakowanie:
  pudełko: prezent zapakowany
  kiełbasa: nie można zapakować
  lampa: nie można zapakować
  kolczyki: prezent zapakowany
  płyta: nie można zapakować
  pierścionek: prezent zapakowany

ponowne pakowanie:
  kiełbasa: prezent zapakowany
  lampa: nie można zapakować
  płyta: nie można zapakować

podsumowanie:
  zapakowane prezenty: 4
  zużyty papier: 596 cm²
  zużyta wstążka: 376 cm
```

## 2. Pojazdy

Zaimplementuj klasy umożliwiające zarządzanie flotą pojazdów, w tym dodawanie pojazdów do floty, usuwanie ich z floty, wypożyczanie i zwracanie. Każdy pojazd ma unikalny numer rejestracyjny, markę, model, rok produkcji oraz informację o dostępności do wypożyczenia.

### 2.1. Klasa `Pojazd`

Napisz klasę `Pojazd(marka, model, rok_produkcji)` reprezentującą pojedynczy pojazd.

**Pula numerów rejestracyjnych**

Numery rejestracyjne są pobierane ze wspólnej dla wszystkich pojazdów puli, początkowo pustej. Napisz metodę statyczną `uzupelnij_pule_numerow(nowe_numery)`, która dopisuje numery z podanej listy napisów na końcu puli, zachowując ich kolejność.

Możesz założyć, że podczas uzupełniania puli podawane są wyłącznie nowe, niepowtarzające się numery (również względem numerów podanych we wcześniejszych wywołaniach metody). Nie musisz implementować sprawdzania tego (ale możesz, zastanów się w jaki sposób metoda powinna zareagować w przypadku wykrycia takiej sytuacji).

**Konstruktor i pola**

Konstruktor przyjmuje markę i model (napisy) oraz rok produkcji (dodatnią liczbę całkowitą). Przekazanie argumentu niewłaściwego typu powoduje zgłoszenie wyjątku `TypeError`, a przekazanie niedodatniego roku produkcji — wyjątku `ValueError`.

Podczas tworzenia obiektu pierwszy numer rejestracyjny z puli zostaje przypisany do pojazdu i usunięty z puli dostępnych numerów. Jeżeli pula jest pusta, konstruktor zgłasza wyjątek `ValueError` z komunikatem `"wyczerpana pula numerów"`. Nieudana próba utworzenia pojazdu nie powoduje zużycia numeru rejestracyjnego.

Obiekt ma następujące pola:

- `nr_rejestracyjny` — numer rejestracyjny pojazdu (napis),
- `marka` — marka pojazdu,
- `model` — model pojazdu,
- `rok_produkcji` — rok produkcji,
- `dostepny` — informacja o tym, czy pojazd jest dostępny do wypożyczenia (`True` — dostępny, `False` — zarezerwowany).

Nowo utworzony pojazd jest dostępny do wypożyczenia. Przyjmij, że numer rejestracyjny pojazdu nie jest zmieniany po utworzeniu obiektu.

**Metody**

- `zarezerwuj()` — rezerwuje pojazd (zmienia wartość pola `dostepny` na `False`). Jeżeli pojazd nie jest dostępny, zgłasza wyjątek `ValueError` z komunikatem `"pojazd nie jest dostępny"`,
- `zwolnij()` — zwalnia rezerwację pojazdu (zmienia wartość pola `dostepny` na `True`). Jeżeli pojazd nie jest zarezerwowany, zgłasza wyjątek `ValueError` z komunikatem `"pojazd nie jest zarezerwowany"`.

Zaimplementuj również metodę `__repr__` zwracającą czytelną tekstową reprezentację pojazdu zawierającą nazwę klasy i wartości wszystkich powyższych pól (patrz przykład).

**Uwaga:** W przypadku klasy `Prezent` reprezentacja w postaci wywołania konstruktora pozwala odtworzyć nazwę i wymiary prezentu (choć nie jego identyfikator). W przypadku klasy `Pojazd` taka reprezentacja pomijałaby istotne informacje o obiekcie: numer rejestracyjny i aktualną dostępność. Użyj więc reprezentacji opisowej w nawiasach ostrych (`<...>`), analogicznie do niektórych wbudowanych typów Pythona (np. obiektów plikowych).

**Przykład użycia:**

```python-repl
>>> ford = Pojazd("Ford", "Fiesta", 2001)
Traceback (most recent call last):
    ...
ValueError: wyczerpana pula numerów

>>> Pojazd.uzupelnij_pule_numerow(["XT 31886", "DO 5930"])
>>> ford = Pojazd("Ford", "Fiesta", 2001)
>>> ford
<Pojazd nr_rejestracyjny='XT 31886' marka='Ford' model='Fiesta' rok_produkcji=2001 dostepny=True>
>>> syrena = Pojazd("Syrena", "105", 1975)
>>> syrena
<Pojazd nr_rejestracyjny='DO 5930' marka='Syrena' model='105' rok_produkcji=1975 dostepny=True>

>>> aston_martin = Pojazd("Aston Martin", "Vantage", 2008)
Traceback (most recent call last):
    ...
ValueError: wyczerpana pula numerów
>>> Pojazd.uzupelnij_pule_numerow(["YR 3001", "ZV 33110", "6Q 893D"])
>>> aston_martin = Pojazd("Aston Martin", "Vantage", 2008)

>>> aston_martin.zarezerwuj()
>>> aston_martin.dostepny
False
>>> aston_martin
<Pojazd nr_rejestracyjny='YR 3001' marka='Aston Martin' model='Vantage' rok_produkcji=2008 dostepny=False>
>>> aston_martin.zarezerwuj()
Traceback (most recent call last):
    ...
ValueError: pojazd nie jest dostępny
>>> aston_martin.zwolnij()
>>> aston_martin.dostepny
True
```

### 2.2. Klasa `FlotaPojazdow`

Napisz klasę `FlotaPojazdow` reprezentującą flotę pojazdów. Konstruktor nie przyjmuje żadnych argumentów — nowo utworzona flota jest pusta.

**Pola**

- `liczba_pojazdow` — liczba wszystkich pojazdów we flocie,
- `liczba_wypozyczonych` — liczba wypożyczonych (zarezerwowanych) pojazdów we flocie.

**Metody**

- `dodaj_pojazd(pojazd)` — dodaje do floty przekazany obiekt klasy `Pojazd`. Jeżeli we flocie jest już pojazd o takim samym numerze rejestracyjnym, metoda zgłasza wyjątek `ValueError` z komunikatem `"pojazd o podanym numerze jest już we flocie"`.
- `usun_pojazd(nr_rejestracyjny)` — usuwa z floty pojazd o podanym numerze rejestracyjnym. Jeżeli pojazd jest zarezerwowany, metoda zgłasza wyjątek `ValueError` z komunikatem `"nie można usunąć zarezerwowanego pojazdu"`.
- `wypozycz_pojazd(nr_rejestracyjny)` — wypożycza pojazd o podanym numerze rejestracyjnym, wywołując jego metodę `zarezerwuj()`.
- `zwroc_pojazd(nr_rejestracyjny)` — zwraca wypożyczony pojazd o podanym numerze rejestracyjnym, wywołując jego metodę `zwolnij()`.
- `wyszukaj_pojazd(nr_rejestracyjny)` — zwraca należący do floty obiekt pojazdu o podanym numerze rejestracyjnym lub `None`, jeżeli we flocie nie ma takiego pojazdu.
- `dostepne_pojazdy()` — zwraca nową listę dostępnych (niezarezerwowanych) pojazdów w kolejności ich dodania do floty.
- `stan()` — zwraca krotkę `(liczba_wypozyczonych, liczba_pojazdow)`.

Metody `usun_pojazd`, `wypozycz_pojazd` i `zwroc_pojazd` zgłaszają wyjątek `ValueError` z komunikatem `"nie ma takiego pojazdu"`, jeżeli we flocie nie ma pojazdu o podanym numerze rejestracyjnym.

Po każdej udanej operacji wartości obu liczników mają odpowiadać rzeczywistemu stanowi floty (również w przypadku dodania już zarezerwowanego pojazdu). Nieudane operacje nie zmieniają stanu floty ani pojazdów. Przyjmij, że pojazd może należeć najwyżej do jednej floty, a pojazdy należące do floty wypożyczamy i zwracamy wyłącznie za pomocą metod floty, bez bezpośredniego zmieniania ich dostępności.

Flota przechowuje referencje do otrzymanych obiektów pojazdów, a nie ich kopie. Usunięcie pojazdu z floty nie powoduje zwrócenia jego numeru rejestracyjnego do puli — pojazd nadal może istnieć poza flotą.

**Przykład użycia:**

```python-repl
>>> Pojazd.uzupelnij_pule_numerow(["XT 31886", "DO 5930", "YR 3001", "ZV 33110", "6Q 893D"])
>>> ford = Pojazd("Ford", "Fiesta", 2001)
>>> syrena = Pojazd("Syrena", "105", 1975)
>>> aston_martin = Pojazd("Aston Martin", "Vantage", 2015)
>>> volvo = Pojazd("Volvo", "XC70", 2010)
>>> maluch = Pojazd("Fiat", "126p Cabrio", 1994)
>>> flota = FlotaPojazdow()
>>> for p in [ford, syrena, aston_martin, volvo, maluch]:
...     flota.dodaj_pojazd(p)

>>> flota.dodaj_pojazd(syrena)
Traceback (most recent call last):
    ...
ValueError: pojazd o podanym numerze jest już we flocie

>>> flota.wyszukaj_pojazd("HKI 4614")  # zwraca None
>>> flota.wyszukaj_pojazd("DO 5930")
<Pojazd nr_rejestracyjny='DO 5930' marka='Syrena' model='105' rok_produkcji=1975 dostepny=True>

>>> flota.wypozycz_pojazd("DO 5930")
>>> syrena.dostepny
False
>>> flota.wypozycz_pojazd("DO 5930")
Traceback (most recent call last):
    ...
ValueError: pojazd nie jest dostępny

>>> flota.stan()
(1, 5)

>>> dostepne = flota.dostepne_pojazdy()
>>> for p in dostepne:
...     print(p.marka, p.model)
Ford Fiesta
Aston Martin Vantage
Volvo XC70
Fiat 126p Cabrio

>>> flota.usun_pojazd("HKI 4614")
Traceback (most recent call last):
    ...
ValueError: nie ma takiego pojazdu

>>> flota.usun_pojazd("DO 5930")
Traceback (most recent call last):
    ...
ValueError: nie można usunąć zarezerwowanego pojazdu

>>> flota.zwroc_pojazd("DO 5930")
>>> flota.usun_pojazd("DO 5930")
>>> flota.stan()
(0, 4)
```

### 2.3. Pojazdy specjalne

Napisz dwie klasy pochodne klasy `Pojazd`. Numery rejestracyjne wszystkich pojazdów (również obiektów klas pochodnych) pobierane są z tej samej puli.

**Klasa `SamochodCiezarowy`**

Napisz klasę `SamochodCiezarowy(marka, model, rok_produkcji, ladownosc)` reprezentującą samochód ciężarowy. Dodatkowy argument konstruktora określa ładowność pojazdu w tonach (dodatnia, skończona liczba zmiennoprzecinkowa). Wartość przechowywana jest w polu `ladownosc`.

Zaimplementuj metodę `__repr__` uwzględniającą nazwę klasy, wszystkie dane pojazdu i jego ładowność.

**Klasa `Autobus`**

Napisz klasę `Autobus(marka, model, rok_produkcji, liczba_miejsc)` reprezentującą autobus. Dodatkowy argument konstruktora określa liczbę miejsc pasażerskich (dodatnia liczba całkowita). Wartość przechowywana jest w polu `liczba_miejsc`.

Zaimplementuj metodę `__repr__` uwzględniającą nazwę klasy, wszystkie dane pojazdu i liczbę miejsc.

**Funkcje**

Napisz następujące funkcje:

- `posortowane_wg_ladownosci(samochody_ciezarowe)` — dla sekwencji obiektów klasy `SamochodCiezarowy` zwraca nową listę samochodów posortowaną malejąco według ładowności,
- `minimalna_liczba_ciezarowych(ladunek, samochody_ciezarowe)` — zwraca najmniejszą liczbę samochodów z podanej sekwencji potrzebnych do przewiezienia ładunku o masie `ladunek` (w tonach). Jeżeli łączna ładowność wszystkich samochodów jest mniejsza niż masa ładunku, zgłasza wyjątek `ValueError` z komunikatem `"za duży ładunek"`,
- `posortowane_wg_liczby_miejsc(autobusy)` — dla sekwencji obiektów klasy `Autobus` zwraca nową listę autobusów posortowaną malejąco według liczby miejsc;
- `minimalna_liczba_autobusow(liczba_pasazerow, autobusy)` — zwraca najmniejszą liczbę autobusów z podanej sekwencji potrzebnych do przewiezienia podanej liczby pasażerów. Jeżeli łączna liczba miejsc jest mniejsza niż liczba pasażerów, zgłasza wyjątek `ValueError` z komunikatem `"za dużo pasażerów"`.

Przyjmij, że masa ładunku jest nieujemną, skończoną liczbą, liczba pasażerów — nieujemną liczbą całkowitą, a każdy pojazd występuje w przekazanej sekwencji najwyżej raz. Ładunek można dowolnie dzielić między samochody, a pasażerów dowolnie rozdzielać między autobusy (prawie dowolnie &mdash; zarówno liczba pasażerów jak i liczba miejsc są liczbami całkowitymi &mdash; rozdzielenie pojedynczego pasażera pomiędzy dwa autobusy jest niewskazane). Dla zerowej masy ładunku lub zerowej liczby pasażerów odpowiednia funkcja zwraca zero.

Funkcje nie zmieniają przekazanych sekwencji ani stanu pojazdów.

**Przykład użycia klasy `SamochodCiezarowy` i funkcji:**

```python-repl
>>> Pojazd.uzupelnij_pule_numerow(["XT 31886", "DO 5930", "YR 3001", "ZV 33110"])
>>> star = SamochodCiezarowy("Star", "200", 1990, 6.0)
>>> star
<SamochodCiezarowy nr_rejestracyjny='XT 31886' marka='Star' model='200' rok_produkcji=1990 dostepny=True ladownosc=6.0>
>>> volvo = SamochodCiezarowy("Volvo", "FH", 2023, 25.0)
>>> zuk = SamochodCiezarowy("FSC", "Żuk", 1975, 0.85)
>>> iveco = SamochodCiezarowy("Iveco", "Daily", 2018, 3.5)

>>> ciezarowe = [star, volvo, zuk, iveco]
>>> posortowane_ciezarowe = posortowane_wg_ladownosci(ciezarowe)
>>> for c in posortowane_ciezarowe:
...     print(f"{c.marka} {c.model}, {c.ladownosc:.3f} t")
Volvo FH, 25.000 t
Star 200, 6.000 t
Iveco Daily, 3.500 t
FSC Żuk, 0.850 t

>>> minimalna_liczba_ciezarowych(0, ciezarowe)
0
>>> minimalna_liczba_ciezarowych(15.0, ciezarowe)
1
>>> minimalna_liczba_ciezarowych(32.5, ciezarowe)
3
>>> minimalna_liczba_ciezarowych(35.351, ciezarowe)
Traceback (most recent call last):
    ...
ValueError: za duży ładunek
```

**Przykład użycia klasy `Autobus` i funkcji:**

```python-repl
>>> Pojazd.uzupelnij_pule_numerow(["HKI 4614", "JH 541G", "UH 897O", "UX 11036"])
>>> nysa = Autobus("Nysa", "522", 1980, 12)
>>> mercedes = Autobus("Mercedes-Benz", "Sprinter Transfer", 2020, 18)
>>> autosan = Autobus("Autosan", "H9-21", 1985, 46)
>>> setra = Autobus("Setra", "S 516 HD", 2022, 55)
>>> autobusy = [nysa, mercedes, autosan, setra]

>>> posortowane_autobusy = posortowane_wg_liczby_miejsc(autobusy)
>>> for a in posortowane_autobusy:
...     print(f"{a.marka} {a.model}, {a.liczba_miejsc} miejsc")
Setra S 516 HD, 55 miejsc
Autosan H9-21, 46 miejsc
Mercedes-Benz Sprinter Transfer, 18 miejsc
Nysa 522, 12 miejsc

>>> minimalna_liczba_autobusow(10, autobusy)
1
>>> minimalna_liczba_autobusow(110, autobusy)
3
>>> minimalna_liczba_autobusow(132, autobusy)
Traceback (most recent call last):
    ...
ValueError: za dużo pasażerów
```

### 2.4. Program wykorzystujący klasy pojazdów

Napisz program wykorzystujący klasy `Pojazd`, `SamochodCiezarowy`, `Autobus` i `FlotaPojazdow`. Program kolejno:

1. Uzupełnia pulę numerów rejestracyjnych przykładowymi numerami.
2. Tworzy listę pojazdów zawierającą co najmniej po jednym obiekcie każdej z trzech klas pojazdów.
3. Tworzy flotę pojazdów i dodaje do niej wszystkie utworzone pojazdy.
4. Wyświetla stan floty (liczbę wszystkich i liczbę wypożyczonych pojazdów).
5. Wypożycza wybrane pojazdy (co najmniej jeden).
6. Ponownie wyświetla stan floty.
7. Wyświetla wszystkie dostępne pojazdy.
8. Próbuje usunąć jeden z wypożyczonych pojazdów z floty i wyświetla informację o wyniku tej operacji (usunięcie nie powinno się udać).
9. Zwraca ten pojazd, zwalniając jego rezerwację.
10. Ponownie próbuje usunąć ten sam pojazd i wyświetla informację o wyniku (tym razem usunięcie powinno się udać).
11. Wyświetla końcowy stan floty.

Wszystkie operacje na flocie i wypożyczeniach wykonuj za pomocą metod klasy `FlotaPojazdow`. Sprawdź, czy flota współpracuje ze wszystkimi klasami pojazdów bez konieczności modyfikowania jej implementacji.

**Przykładowe dane:**

```python
Pojazd.uzupelnij_pule_numerow(
    ["XT 31886", "DO 5930", "YR 3001", "ZV 33110", "6Q 893D", "HKI 4614"]
)

ford = Pojazd("Ford", "Fiesta", 2001)
syrena = Pojazd("Syrena", "105", 1975)
star = SamochodCiezarowy("Star", "200", 1990, 6.0)
zuk = SamochodCiezarowy("FSC", "Żuk", 1975, 0.85)
nysa = Autobus("Nysa", "522", 1980, 12)
mercedes = Autobus("Mercedes-Benz", "Sprinter Transfer", 2020, 18)

pojazdy = [ford, syrena, star, zuk, nysa, mercedes]
```

Jeżeli program wypożycza pojazdy o numerach `DO 5930` i `YR 3001`, a następnie dwukrotnie próbuje usunąć z floty pojazd o numerze `DO 5930` (przed zwolnieniem rezerwacji i po jej zwolnieniu), wynik może wyglądać tak:

```text
Stan floty:
  liczba pojazdów: 6
  zarezerwowane: 0

Stan floty:
  liczba pojazdów: 6
  zarezerwowane: 2

Dostępne pojazdy:
  Ford Fiesta [XT 31886]
  FSC Żuk [ZV 33110]
  Nysa 522 [6Q 893D]
  Mercedes-Benz Sprinter Transfer [HKI 4614]

Nie można usunąć pojazdu o numerze DO 5930.

Pojazd o numerze DO 5930 został usunięty.

Stan floty:
  liczba pojazdów: 5
  zarezerwowane: 1
```
