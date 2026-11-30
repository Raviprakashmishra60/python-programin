f = open("chapter9/PS/poem.txt")
content = f.read()
if("wisdom" in content):
    print("The word wisdom is present in the content")
else:
    print("The word wisdom is not present in this content")    

f.close()