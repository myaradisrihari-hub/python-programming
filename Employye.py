class Employee:
    def __init__(self,role,department, salary):
        self.role= role
        self.department= department
        self.salary= salary
    def showdetails(self):
        print("role is :", self.role)
        print("department is :", self.department)
        print("salary is :", self.salary)

class Engineer(Employee):
    def __init__(self, name, age):
        self.name= name
        self.age= age
        super().__init__("Engineer", "Development", 70000)
eng1=Engineer("John", 30)
eng1.showdetails()
print("name is :", eng1.name)
print("age is :", eng1.age)