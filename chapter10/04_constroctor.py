class Employee:
    language = "Python"
    salary = 12000000

    def __init__(self, name, salary, language): # dunder method which is automatically called
        self.name = name
        self.salary = salary
        self.language = language
        
        print("I am creating an object")

    def getInfo(self):
        print(f"The language is {self.language}. the salary is {self.salary}")

    @staticmethod
    def greet():
        print("Good morning")


ravi = Employee("Ravi", 13000000, "JavaScript")
# ravi.name = "Ravi"
print(ravi.name, ravi.salary, ravi.langauge)                 

# rohan = Employee()