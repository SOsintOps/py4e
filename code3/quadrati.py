import time

cache = dict()

def calculate_square(number):
    if number in cache:
        print(number, '-> trovato in cache:', cache[number])
        return cache[number]
    time.sleep(0.2)
    result = number ** 2
    cache[number] = result
    print(number, '-> calcolato ora:', result)
    return result

numbers = [3, 5, 3, 8, 5, 3]
for n in numbers:
    calculate_square(n)

print('Valori distinti calcolati:', len(cache))
