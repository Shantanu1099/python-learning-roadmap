class ExampleClass:
    # pass
    num_of_instances = 0
    classVar = "This is a class variable"

    def __init__(self, value: int):
        self.value: int = value
        ExampleClass.num_of_instances += (
            1  # Increment the class variable to keep track of the number of instances
        )

        print(f"Number of instances: {ExampleClass.num_of_instances}")

    def display_value(self):
        print(f"The value is: {self.value}")

    @classmethod
    def class_method(cls, var):
        cls.classVar = var
        print(cls.classVar)
        print("This is a class method.")
        print(f"Number of instances: {cls.num_of_instances}")

    @staticmethod
    def static_method():
        print("This is a static method.")
        print(f"Number of instances: {ExampleClass.num_of_instances}")
        # Static methods do not have access to class variables or instance variables nor do they have access to the class or instance itself. They are just regular functions that happen to be defined inside a class.
        # print(cls.classVar)  # This would raise an error
        # print(self.value)  # This would also raise an error


object1 = ExampleClass(value=10)

# class method can be called using the instance
object1.class_method("This is a new class variable")

# class method can be called using the class name
ExampleClass.class_method("This is another new class variable")

# static method can be called using the instance
object1.static_method()

# static method can be called using the class name
ExampleClass.static_method()

# ExampleClass(value=20).display_value()
# print(object1.__dict__)
# print(ExampleClass.__dict__)
