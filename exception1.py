#Multiple try except blocks
try:
    n1=int(input("Enter the first number:"))
    n2=int(input("Enter the second number:"))
    r=n1//n2
    print(r)
except ValueError:
    print("Value Error")
except ZeroDivisionError as z:
    print(z)    #description
    print(type(z))  #type of exception
    #print("Zero Division Error")
except:
    print("Invalid")
else:
    pass