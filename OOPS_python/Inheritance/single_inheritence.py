#single_inheritence
# Definition: Single inheritance occurs when one child class inherits from one parent class.
class parent:
    def show(self):
        print("parent class")

class child(parent):
    def display(self):
        print("Child class")

obj = child()
obj.show()
obj.display()