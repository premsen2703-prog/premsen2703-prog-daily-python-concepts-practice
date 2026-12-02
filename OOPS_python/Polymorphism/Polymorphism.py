# Polymorphism
# Polymorphism means one interface or operation can have different behaviors,
# depending on the object or data involved.

class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

def make_sound(animal):
    animal.sound()

d = Dog()
c = Cat()

make_sound(d)
make_sound(c)

#Types and related forms:
# - Method overriding.
# - Operator overloading.
# - Duck typing.
# - Method overloading concepts.

# Important distinction:
# - Overriding: Child class replaces or extends a parent method's implementation.
# - Overloading: Similar method name with different parameter patterns.
# - Python's @singledispatchmethod also supports type-based method dispatch.