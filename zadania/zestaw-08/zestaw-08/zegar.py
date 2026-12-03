class Zegar:
    def __init__(self, godzina, minuta, sekunda):
        self.godzina = godzina
        self.minuta = minuta
        self.sekunda = sekunda


    def tik(self):
        self.sekunda += 1

        if self.sekunda == 60:
            self.sekunda = 0
            self.minuta += 1

            if self.minuta == 60:
                self.minuta = 0
                self.godzina += 1


    def __add__(self, z):

        sekundy_self = 3600 * self.godzina + 60 * self.minuta + self.sekunda
        sekundy_z = 3600 * z.godzina + 60 * z.minuta + z.sekunda

        suma_sekund = sekundy_self + sekundy_z

        return Zegar(suma_sekund // 3600,
                     (suma_sekund // 60) % 60, suma_sekund % 60)


    def __str__(self):
        return '{:2}:{:2}:{:2}'.format(self.godzina, self.minuta, self.sekunda)


    def __repr__(self):
        return 'Zegar({}, {}, {})'.format(self.godzina, self.minuta,
                                          self.sekunda)

    def __eq__(self, z):
        return self.godzina == z.godzina and \
            self.minuta == z.minuta and self.sekunda == z.sekunda
