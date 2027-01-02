import json

data = '''
[
  {"titolo": "Il nome della rosa", "anno": 1980},
  {"titolo": "Se questo è un uomo", "anno": 1947},
  {"titolo": "Il visconte dimezzato", "anno": 1952}
]'''

books = json.loads(data)
print('Numero di libri:', len(books))
year_sum = 0
for book in books:
    print(book['titolo'], '-', book['anno'])
    year_sum += book['anno']
print('Anno medio di pubblicazione:', round(year_sum / len(books)))
