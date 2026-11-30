a = int(input("Enter your age: "))
#if elif ladder
if(a>=18):
    print("you are above the age of consent")
    print("Good for you")

elif(a<0):
    print("You are entering an invalid age") 

elif(a==0):
    print("you are enter 0 which are not valid age")  
    
else:
    print("you are below the age of consent")

    print("End of program")