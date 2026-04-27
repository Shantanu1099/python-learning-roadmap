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


object1 = ExampleClass(value=10)
object1.display_value()
object1.classVar = "This is an instance variable"


ExampleClass(value=20).display_value()
print(object1.__dict__)
print(ExampleClass.__dict__)
