# Example and revision of hierarchical model

# Create a base class called Employee with attributes like name and salary.
# Now create two classes: Manager and Developer that inherit from Employee.
# Add methods in both child classes to display their specific roles.


class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def display_info(self):
        print(f" Name :  {self.name} | Salary : {self.salary}")


class Manager(Employee):
    def __init__(self, name, salary,role):
        super().__init__(name, salary)
        self.role=role

    def display_info(self):
        print(f" Name :  {self.name} | Salary : {self.salary} | Role : {self.role}")

class Developer(Employee):
    def __init__(self, name, salary,role):
        super().__init__(name, salary)
        self.role=role

    def display_info(self):
        print(f" Name :  {self.name} | Salary : {self.salary} | Role : {self.role}")
        

obj_1=Employee("Rahul",50000)
obj_1.display_info()

obj_2=Manager("Rahul",50000,"Manager")
obj_2.display_info()

obj_3=Developer("Sneha",60000,"developer")
obj_3.display_info()
