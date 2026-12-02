#class is a blueprint for creating objects.
#  It defines a set of attributes and methods that the created objects will have.
# - A class is defined using the class keyword.
# - A class can contain variables and functions.
# - A class itself is a blueprint.
class student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

#Objects are created using a class.
s1 = student("Prem", 21, "A")
print(s1.name)  # Output: Prem
print(s1.age)   # Output: 21
print(s1.grade) # Output: A


