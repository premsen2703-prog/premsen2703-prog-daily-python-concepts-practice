#attributes are the variable associated with class or an object. 
# They store information about an object

#there are two types of major categories:
#1). Instance attributes
#2). class attributes

#example:
class student:
    college = "ABC college" # class attribute

    def __init__(self, name, age):
        self.name = name#instance attribute
        self.age = age#instance attribute

s1 = student("Prem", 21)
print(s1.name)
print(s1.age)
print(s1.college)
