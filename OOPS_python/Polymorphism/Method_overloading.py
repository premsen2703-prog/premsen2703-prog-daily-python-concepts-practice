# Method Overloading Concepts
# Definition: Method overloading means defining multiple methods with the same name but different parameter lists.

# Unlike Java or C++, Python does not support traditional method overloading through multiple definitions with different signatures.

# However, similar behavior can be achieved using default arguments, *args, or other techniques.

#Example using default arguments:
class Calculator:
    def add(self, a, b = 0, c = 0):
        return a + b + c

obj = Calculator()

print(obj.add(10,20))
print(obj.add(10,20,30))
print(obj.add(50))

# *Example using args:
class Calculator():
    def add(self, *numbers):
        return sum(numbers)

obj = Calculator()

print(obj.add(10,20))
print(obj.add(10, 20, 30))
print(obj.add(10, 20, 30, 40))