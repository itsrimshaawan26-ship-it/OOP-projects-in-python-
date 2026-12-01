# Zoo project
from abc import ABC, abstractmethod
import random


#: Abstraction (Parent Class)

class Animal(ABC):

    zoo_name = "The Python Zoo"
    def __init__(self, name, species):
        self.name = name
        self.species = species
    def make_sound(self):
        pass
    def eat(self):
        pass


# Part 2: Inheritance (Child Classes)

class Lion(Animal):
    def __init__(self, name):
        super().__init__(name, species="Lion")
    def make_sound(self):
        print("Roar!")
    def eat(self):
        print(f"{self.name} eats a large piece of meat.")

class Monkey(Animal):

    def __init__(self, name):
        super().__init__(name, species="Monkey")
    def make_sound(self):
        print("Ooh ooh aah aah!")
    def eat(self):
        print(f"{self.name} peels and eats a banana.")


#: Encapsulation
class Zookeeper:
    def __init__(self, name):
        self.name = name
        self._employee_id = random.randint(1000, 9999)
        self.__salary = 45000
# : Polymorphism

animals = [
    Lion("Leo"),
    Monkey("Momo")
]
zookeeper = Zookeeper("Hamza")
for animal in animals:

    print("\nAnimal:", animal.name)
    print("Species:", animal.species)

    animal.make_sound()
    animal.eat()

    print(f"{animal.name} lives at {animal.zoo_name}")
print("\nZookeeper:", zookeeper.name)
print("Employee ID:", zookeeper._employee_id)
print("\nZoo Name:", Lion.zoo_name)





