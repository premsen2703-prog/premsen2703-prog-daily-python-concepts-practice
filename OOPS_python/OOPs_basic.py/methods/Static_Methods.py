# Static methods are methods that belong to a class's namespace but do not automatically 
# receive an instance or class reference.
# They are created using @staticmethod.
class claculator:

    @staticmethod
    def add(a, b):
        return a + b

result = claculator.add(10, 20)
print(result)