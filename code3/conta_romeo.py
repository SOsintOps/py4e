import urllib.request

url = 'http://data.pr4e.org/romeo.txt'
fhand = urllib.request.urlopen(url)
lines = 0
words = 0
chars = 0
for line in fhand:
    text = line.decode()
    lines += 1
    words += len(text.split())
    chars += len(text)

print('Righe:', lines)
print('Parole:', words)
print('Caratteri:', chars)
