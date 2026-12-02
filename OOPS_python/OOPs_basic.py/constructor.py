#constructor is special initialization method that is automatically called when an object is  created.
#in python, __init__() is commonly called the constructor, althrough technically it is the intializer.
# object creation is itself is handled by __new__().
class student:
    def __init__(self, name ,age):
        self.name = name
        self.age = age

s1 = student("Prem", 21)
print(s1.name)
print(s1.age)

# __init__() initializes an object's attributes.
# It is automatically called during normal object creation.
# It can accept parameters.
# It does not return a value other than None.

# Types of constructors (common teaching classification):

# 1. Default-style initializer:
class student:
    def __init__(self):

        self.name = "rahul"

s1 = student()
print(s1.name)

#2. Parameterized initializer:
class student:
    def __init__(self, name):
        self.name = name

s1 = student("Amit")
print(s1.name)

