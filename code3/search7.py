fname = input('Inserisci nome file: ')
try:
    fhand = open(fname)
except:
    print('Impossibile aprire il file:', fname)
    exit()
count = 0
for line in fhand:
    if line.startswith('Subject:'):
        count = count + 1
print('Ci sono', count, "righe 'Subject' in", fname)
