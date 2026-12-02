# Multiple Inheritance
# Multiple inheritance occurs when one child class inherits from two or more parent classes.
class father:
    def skill_1(self):
        print("gardening")

class mother:
    def skill_2(self):
        print("cooking")

class child(father, mother):
    pass

obj = child()

obj.skill_1()
obj.skill_2()
