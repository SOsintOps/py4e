class Book:

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.readings = 0

    def describe(self):
        self.readings = self.readings + 1
        print(self.title, 'di', self.author,
              '- letture:', self.readings)

book1 = Book('Il nome della rosa', 'Umberto Eco')
book2 = Book('Se questo è un uomo', 'Primo Levi')

book1.describe()
book1.describe()
book2.describe()
