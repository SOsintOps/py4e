class Animal:

    def __init__(self, name):
        self.name = name

    def sound(self):
        print(self.name, 'fa un verso generico')

class Dog(Animal):

    def sound(self):
        print(self.name, 'abbaia: Bau!')

animal = Animal('Creatura')
dog = Dog('Fido')

animal.sound()
dog.sound()
print(type(dog))
