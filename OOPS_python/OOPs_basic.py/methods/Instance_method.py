#Instance_method
# Instance methods are methods that operate on individual objects. 
# They take self as their first parameter.
class Student:

    def __init__(self, name):
        self.name = name

    def display(self):
        print("Student name:", self.name)

s1 = Student("Rahul")
s1.display()

# Use self as the first parameter.
# Can access instance variables.
# Can access class variables.
# Can call other instance methods.