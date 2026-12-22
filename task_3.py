class Employy:
    def __init__(self, name, stawka_godzinowa):
        self.name = name
        self.stawka_godzinowa = stawka_godzinowa

    def month_earn(self, hours):
        return self.stawka_godzinowa * hours


class Programista1(Employy):
    def __init__(self, name, stawka_godzinowa, jezyki_programowania):
       
        super().__init__(name, stawka_godzinowa)
        self.jezyki_programowania = jezyki_programowania


programista1 = Programista1("Paweł", 80,"Python")


hours = int(input("Podaj liczbę godzin: "))
pensja = programista1.month_earn(hours)

print("Imię:", programista1.name)
print("Stawka godzinowa:", programista1.stawka_godzinowa)
print("Języki programowania:", programista1.jezyki_programowania)
print("Pensja:", pensja, "zł")