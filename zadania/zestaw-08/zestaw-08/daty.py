def poprawna_data(rok, miesiac, dzien):
    return poprawny_rok(rok) and poprawny_miesiac(miesiac) and \
        poprawny_dzien(rok, miesiac, dzien)


def poprawny_rok(rok):
    return rok >= 1


def poprawny_miesiac(miesiac):
    return miesiac >= 1 and miesiac <= 12


def poprawny_dzien(rok, miesiac, dzien):
    return dzien >= 1 and dzien <= ostatni_dzien(rok, miesiac)


def ostatni_dzien(rok, miesiac):
    if miesiac == 2:

        if rok_przestepny(rok):
            return 29
        else:
            return 28

    elif miesiac in (4, 6, 9, 11):
        return 30
    else:
        return 31


def rok_przestepny(rok):
    if rok % 4 == 0:
        if rok % 100 == 0:
            if rok % 400 == 0:
                return True
            else:
                return False
        else:
            return True
    else:
        return False
