text = """Python è un linguaggio semplice. Python è anche potente.
Imparare Python apre molte porte: con Python puoi fare automazione,
analisi dei dati e molto altro."""

words = text.lower()
for mark in [',', '.', ':']:
    words = words.replace(mark, '')
words = words.split()

counts = dict()
for word in words:
    counts[word] = counts.get(word, 0) + 1

ranking = list()
for word, count in list(counts.items()):
    ranking.append((count, word))
ranking.sort(reverse=True)

print('Parole totali:', len(words))
print('Parole distinte:', len(counts))
print('Le 3 parole più frequenti:')
for count, word in ranking[:3]:
    print(' ', word, '->', count)
