# name="ravi"
# print(len(name))
# print(name.endswith("vi"))
# print(name.startswith("ra"))
# print(name.capitalize())

name = "Hello Ravi"
print(name.replace("Ravi", "Student"))

# name = input("Enter your name: ")
# print("Original:", name)
# print("Uppercase:", name.upper())
# print("Lowercase:", name.lower())
# print("Title:", name.title())
# print("Length:", len(name))
# print("First character:", name[0])
# print("Last character:", name[-1])
# print("Reversed:", name[::-1])

text = "Python is easy and Python is powerful"

print(text.find("easy"))       # 10
print(text.index("Python"))    # 0
print(text.count("Python"))    # 2
print(text.startswith("Python")) # True
print(text.endswith("powerful")) # True