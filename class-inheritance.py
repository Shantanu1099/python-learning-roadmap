class Employees:
    # pass
    num_of_instances = 0
    raise_amount = 1.05
    classVar = "This is a class variable"

    def __init__(self, first_name: str, last_name: str, pay: int):
        self.first_name = first_name
        self.last_name = last_name
        self.pay: int = pay
        print(
            f"First name: {self.first_name}, Last name: {self.last_name}, Pay: {self.pay}"
        )
        Employees.num_of_instances += 1
        print(f"Number of instances: {Employees.num_of_instances}")

    @classmethod
    def class_method(cls, var):
        cls.classVar = var
        print(cls.classVar)
        print("This is a class method.")
        print(f"Number of instances: {cls.num_of_instances}")

    @staticmethod
    def static_method():
        print("This is a static method.")
        print(f"Number of instances: {Employees.num_of_instances}")
        # Static methods do not have access to class variables or instance variables nor do they have access to the class or instance itself. They are just regular functions that happen to be defined inside a class.
        # print(cls.classVar)  # This would raise an error
        # print(self.value)  # This would also raise an error

    def raise_pay(self):
        self.pay = int(self.pay * self.raise_amount)


class Developer(Employees):
    raise_amount = 1.10

    def __init__(
        self, first_name: str, last_name: str, pay: int, prog_lang: str = "Python"
    ):
        super().__init__(first_name, last_name, pay)
        self.prog_lang = prog_lang
        # Employees.__init__(
        #     self, first_name, last_name, pay
        # )  # This is another way to call the parent class's __init__ method. It is not recommended to use this way as it can lead to issues with multiple inheritance.


class Manager(Employees):
    def __init__(self, first_name: str, last_name: str, pay: int, employees=None):
        super().__init__(first_name, last_name, pay)
        if employees is None:
            self.employees = []
        else:
            self.employees = employees

    def add_employee(self, emp):
        if emp not in self.employees:
            self.employees.append(emp)

    def remove_employee(self, emp):
        if emp in self.employees:
            self.employees.remove(emp)

    def print_employees(self):
        for emp in self.employees:
            print(f"---> {emp.first_name} {emp.last_name}")


dev1 = Developer(first_name="John", last_name="Doe", pay=50000, prog_lang="Java")
dev2 = Developer(first_name="Jane", last_name="Smith", pay=60000, prog_lang="Python")

# print(
#     f"{dev1.first_name} {dev1.last_name}'s pay: {dev1.pay} and programming language: {dev1.prog_lang}"
# )
# dev1.raise_pay()
# print(
#     f"{dev1.first_name} {dev1.last_name}'s new pay: {dev1.pay} and programming language: {dev1.prog_lang}"
# )

manager1 = Manager(first_name="Alice", last_name="Johnson", pay=80000, employees=[dev1])
manager1.add_employee(dev2)
manager1.print_employees()
print("-------------------")
manager1.remove_employee(dev1)
manager1.print_employees()


print(isinstance(manager1, Manager))  # True
print(isinstance(manager1, Developer))  # False
print("------------------- subclass -------------------")
print(issubclass(Developer, Employees))  # True
print(issubclass(Manager, Employees))  # True
print(issubclass(Manager, Developer))  # False

# help(Developer) will show the method resolution order (MRO) which shows the order in which Python looks for methods in a hierarchy of classes. In this case, it will show that Developer inherits from Employees, and if a method is not found in Developer, it will look in Employees.
# print(help(Developer))
