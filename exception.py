# try:
#     n1=int(input("Enter first number:"))
#     n2=int(input("Enter second number:"))
#     s=n1+n2
#     print(s)
# except:
#     print("Invalid input")
# else:
#     pass

#write a program that takes a number as input from user and finds the factorial of that number using
#math.factorial(). Use a try except block to handle the value Error if user inputs negaticve number or
#a character input
import math
while(1):
    try:
        n=int(input('Enter the number:'))
        f=math.factorial(n)
        print(f)
    except:
        print("Invalid input")
    else:
        print(f)
        break

#write a program to open a file(eg;text file) in read mode. If the file does not exist|
#catch the exception and print error message "File does not exist"
# try:
#     filename=input("enter the file name:")
#     f=open('filename','r')
# except:
#     print("File does not exist")
# else:
#     pass

