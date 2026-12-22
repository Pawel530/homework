class Film:
    def __init__(self, title, director, year):
        self.title = title
        self.director = director
        self.year = year

    def information(self):
        return f"{self.title} ({self.year}), reżyseria {self.director}"

film_1 = Film("Psy", "Pasokowski", "2015")
film_2 = Film("Brunet wieczorową porą", "Bareja", "1972")

print(film_1.information())
print(film_2.information())