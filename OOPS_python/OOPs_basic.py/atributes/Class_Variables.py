# Class Variables
# Class variables are variables declared inside a class but outside its instance methods. 
# They are shared through the class and are available to its instances.class Student:
class Student:

    college = "ABC College"

    def __init__(self, name):
        self.name = name

s1 = Student("Rahul")
s2 = Student("Amit")

print(s1.college)
print(s2.college)
print(Student.college)

#changing the class variable
Student.college = "XYZ college"
print(s1.college)
print(s2.college)

# Assigning s1.college = "Other College" creates or changes an instance attribute on s1; 
# it does not change the class variable.