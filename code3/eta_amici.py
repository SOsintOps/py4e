ages = [9, 12, 7, 15, 10]
print("Età dei cinque amici:", ages)
count = 0
total = 0
highest = None
for age in ages:
    total = total + age
    if age > 10:
        count = count + 1
    if highest is None or age > highest:
        highest = age
print("Quanti hanno più di 10 anni:", count)
print("Somma delle età:", total)
print("Età più alta:", highest)
