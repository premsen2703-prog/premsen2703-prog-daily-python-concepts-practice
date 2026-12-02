#Instance Variables
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Rahul", 21)
s2 = Student("Amit", 22)

print(s1.name)
print(s2.name)

# Changing an instance variable of one object does not normally change the corresponding variable of another object.