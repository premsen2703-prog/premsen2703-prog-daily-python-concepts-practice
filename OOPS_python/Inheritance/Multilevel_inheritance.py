# Multilevel Inheritance
# Multilevel inheritance occurs when a class inherits from another child class, forming a chain of inheritance.
class grandparent:
    def house(self):
        print("Grandparent's house")


class parent(grandparent):
    def car(self):
        print("Parents Car")

class child(parent):
    def bike(self):
        print("Child's Bike")

obj = child()

obj.house()
obj.car()
obj.bike()