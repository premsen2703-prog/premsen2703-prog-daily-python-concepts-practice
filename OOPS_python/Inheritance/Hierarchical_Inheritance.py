# Hierarchical Inheritance
# Hierarchical inheritance occurs when multiple child classes inherit from the same parent class.
class Animal:
    def eat(self):
        print("Eating")

class Dog(Animal):
    def bark(self):
        print("Barking")

class Cat(Animal):
    def meow(self):
        print("Meowing")

d = Dog()
c = Cat()

d.eat()
d.bark()

c.eat()
c.meow()