#Class Methods
#Class methods are methods that operate on the class itself rather than a particular object. 
#they use cls as their first parameter.
#They are created using the @classmethod decorator.

class student:
    college = "ABC college"

    @classmethod
    def change_college(cls, name):
        cls.college = name

student.change_college("XYZ college")
print(student.college)
s1 = student()
print(s1.college)

# Use the @classmethod decorator.
# Take cls as the first parameter.
# Can access and modify class-level attributes.
# Can be called using the class or an instance.