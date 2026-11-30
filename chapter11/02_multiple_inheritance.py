class Employee:
    company = "ITC"

    def show(self):
        print(f"Employee name: {self.name}")
        print(f"Salary: {self.salary}")


class Coder:
    language = "Python"

    def printLanguage(self):
        print(f"Programming language: {self.language}")


class Programmer(Employee, Coder):
    company = "ITC Infotech"

    def showLanguage(self):
        print(f"{self.name} is good with {self.language}")


b = Programmer()

b.name = "Ravi"
b.salary = 50000

b.show()
b.printLanguage()
b.showLanguage()
