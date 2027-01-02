fname = input("Nome del file da leggere: ")
try:
    fhand = open(fname)
except:
    print("Il file", fname, "non esiste.")
    exit()

search_word = input("Parola da cercare: ").lower()
found_lines = 0
for line in fhand:
    if search_word in line.lower():
        found_lines = found_lines + 1

fout = open("risultato.txt", "w")
fout.write("File analizzato: " + fname + "\n")
fout.write("Parola cercata: " + search_word + "\n")
fout.write("Righe che la contengono: " + str(found_lines) + "\n")
fout.close()
print("Risultato scritto in risultato.txt")
