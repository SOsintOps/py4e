count = 0
while True:
    line = input("Numero positivo ('fine' per finire): ")
    if line == "fine":
        break
    number = int(line)
    if number <= 0:
        continue
    count = count + 1
print("Numeri positivi inseriti:", count)
