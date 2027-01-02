try:
    grade = int(input("Inserisci un voto da 0 a 30: "))
    if grade >= 28:
        rating = "ottimo"
    elif grade >= 24:
        rating = "buono"
    elif grade >= 18:
        rating = "sufficiente"
    else:
        rating = "insufficiente"
    print("Giudizio: " + rating)
except:
    print("Devi inserire un numero intero.")
