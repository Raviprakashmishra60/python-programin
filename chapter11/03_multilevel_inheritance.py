class Employee:
    def __init__(self):
        print("Employee")
        self.a = 10

class Programmer(Employee):
    def __init__(self):
        print("Programmer")
        self.b = 20

o = Programmer()
print(o.a, o.b)

print(o.a, o.b, o.c)

