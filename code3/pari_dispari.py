number = int(input("Inserisci un numero intero: "))
if number > 0:
    sign = "positivo"
elif number < 0:
    sign = "negativo"
else:
    sign = "zero"
if number % 2 == 0:
    parity = "pari"
else:
    parity = "dispari"
print(str(number) + " è " + sign + " e " + parity)
