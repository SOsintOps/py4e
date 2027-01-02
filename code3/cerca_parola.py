fname = "mbox-short.txt"
try:
    fhand = open(fname)
except:
    print("Impossibile aprire il file", fname)
    exit()

word = "java"
total_lines = 0
word_lines = 0
for line in fhand:
    total_lines = total_lines + 1
    if word in line.lower():
        word_lines = word_lines + 1

print("Righe totali:", total_lines)
print("Righe che contengono '" + word + "':", word_lines)
