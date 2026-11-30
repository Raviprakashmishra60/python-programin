class Programmer:
    company = "TechCorp"
    def __init__(self, name, salary, pin):
        self.name = name
        self.salary = salary
        self.pin = pin
p = Programmer("Ravi", 50000, 1234)
print(p.name, p.salary, p.pin, p.company)    
r = Programmer("Bob", 60000, 5678)
print(r.name, r.salary, r.pin, r.company)