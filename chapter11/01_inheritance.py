                                   
class Employee:
    company = "ITC"

    def show(self):
        print(f"Employee name: {self.name}")
        print(f"Salary: {self.salary}")


class Programmer(Employee):
    company = "ITC Infotech"

    def showLanguage(self):
        print(f"{self.name} is good with {self.language}")


a = Employee()
a.name = "Harry"
a.salary = 50000

b = Programmer()
b.name = "Ravi"
b.salary = 80000
b.language = "Python"

a.show()
b.show()
b.showLanguage()

print(a.company, b.company)
