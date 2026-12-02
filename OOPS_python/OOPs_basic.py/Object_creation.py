#object is an instance of a class. 
# It is a real-world entity that has a state and behavior. 
# In Python,it represents a sindividual entity with its own data and access to the class's methods.
class car:# car is the class name
    def __init__(self, model, color, year):
        self.model = model
        self.color = color
        self.year = year

c1 = car("Toyota", "Red", 2020)# c1 is an object of the car class
c2 = car("Honda", "Blue", 2021)# c2 is another object of the car class
#each object is a separate instance
