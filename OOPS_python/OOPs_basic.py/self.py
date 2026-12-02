#self is a conventional parameter representing the current object of a class.
#it allows instance methods to access that object's attributeand methods.
class student:
    def __init__(self, name):#
        self.name = name

    def display(self):
        print(self.name)

s1 = student("Rahul")
s1.display()