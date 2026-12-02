# Method Overriding
# Method overriding occurs when a child class provides its own implementation of a method already defined in its parent class.
class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

d = Dog()
d.sound()