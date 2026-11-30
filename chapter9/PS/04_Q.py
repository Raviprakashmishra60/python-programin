word = "Donkey"

with open("chapter9/PS/file.txt", "r") as f:
    content = f.read()

contentNew = content.replace("Donkey", "######")

with open("file.txt", "w") as f:
    f.write(contentNew)