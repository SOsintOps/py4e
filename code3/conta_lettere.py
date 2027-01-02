word = 'programmazione'

counts = dict()
for letter in word:
    counts[letter] = counts.get(letter, 0) + 1

print('Parola:', word)
for letter in counts:
    print(letter, '->', counts[letter])

searched = input('Quale lettera cerchi? ')
times = counts.get(searched, 0)
print('La lettera', searched, 'compare', times, 'volte')
