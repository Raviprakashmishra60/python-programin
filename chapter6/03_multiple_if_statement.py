a = int(input("enter your age: "))

#If statement no. 1
if(a%2 == 0):
    print("a is even")
    #End of statement no:1

#If statement no:2
if(a>=18):
    print("You are above the age consent")
    print("Good for you")
elif(a<0):
    print("you are entering invalid age ")
else:
    print("You are the below of age consent")
    #End of statement no:2
    print("End of program")    