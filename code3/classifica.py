scores = [('Gaia', 82), ('Marco', 95), ('Marta', 78)]

ranking = list()
for name, score in scores:
    ranking.append((score, name))

ranking.sort(reverse=True)

print('Classifica:')
for score, name in ranking:
    print(name, '->', score)

print('Primo classificato:', ranking[0][1])
