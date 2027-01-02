import random

def fahrenheit_from_celsius(celsius):
    return celsius * 9 / 5 + 32

print(fahrenheit_from_celsius(0))
print(fahrenheit_from_celsius(37))
print(fahrenheit_from_celsius(100))

random_celsius = random.randint(-10, 40)
random_fahrenheit = fahrenheit_from_celsius(random_celsius)
print("Temperatura casuale: " + str(random_celsius) + " gradi C")
print("In Fahrenheit: " + str(random_fahrenheit) + " gradi F")
