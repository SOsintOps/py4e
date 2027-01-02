def min_and_max(numbers):
    return min(numbers), max(numbers)

grades = [7, 9, 6, 8, 10, 5]

smallest, largest = min_and_max(grades)
print('Voto più basso:', smallest)
print('Voto più alto:', largest)
print('Coppia completa:', min_and_max(grades))
