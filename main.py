class Movie:
    def __init__(self, nomi, davomiyligi):
        self.nomi = nomi
        self.davomiyligi = davomiyligi

    def info(self):
        print(f"{self.nomi} - {self.davomiyligi} daqiqa")


class Cinema:
    def __init__(self, title, filmlar=[]):
        self.title = title
        self.filmlar = filmlar

    def film_qoshish(self, film):
        self.filmlar.append(film)
        print(f"Yangi film qo'shildi: {film.nomi}")

    def kino_info(self):
        print(f"Kinozal: {self.title}")

        for film in self.filmlar:
            film.info()


m1 = Movie("Avengers", 180)
m2 = Movie("Inception", 148)

roy = [m1, m2]

c1 = Cinema("Shark", roy)
c1.kino_info()

m3 = Movie("Interstellar", 169)
c1.film_qoshish(m3)
