temperatures = [18, 22, 25, 19, 30, 27, 21]

threshold = 23
above_threshold = list()
for value in temperatures:
    if value > threshold:
        above_threshold.append(value)

average = sum(temperatures) / len(temperatures)

print('Temperature sopra', threshold, 'gradi:', above_threshold)
print('Quante:', len(above_threshold))
print('Media della settimana:', average)
