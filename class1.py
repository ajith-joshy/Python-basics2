#Q1
# class Employee:
#     def __init__(self):
#         self.empid=input("Enter Employee id:")
#         self.name=input("Enter name:")
#         self.age=input("Enter age:")
#         self.place=input("Enter place:")
#         self.salary=input("Enter salary:")
#         self.designation=input('Enter designation:')
#
#     def showdetails(self):
#         print("Name:",self.name)
#         print("Age:",self.age)
#         print("Employee id:",self.empid)
#         print("Place:",self.place)
#
#     def getsalary(self):
#         print("Salary:",self.salary)
#
# E1=Employee()
# E1.showdetails()
# E1.getsalary()

#Q2
#Define a class named Book with attributes - bookid,title,author,page,price,language
#and methods - getauthor(),getprice(),gettitle(),setauthor(),setprice(),settitle()
#create two objects b1 and b2 and call appropriate methods
# class Book:
#     def __init__(self):
#         print("Enter details")
#         self.bookid=input("Enter Book id:")
#         self.title=input("Enter book title:")
#         self.author=input("Enter Author name:")
#         self.page=input("Enter page count:")
#         self.price=input("Enter book price:")
#         self.language=input("Enter the language of book:")
#
#     def getauthor(self):
#         print("Author of the book is",self.author)
#
#     def getprice(self):
#         print("Price of the book is",self.price)
#
#     def gettitle(self):
#         print("Title of the book is",self.title)
#
#     def setauthor(self):
#         a=input("Enter the new book author:")
#         self.title=a
#         print("Name of the new author is",a)
#
#     def setprice(self):
#         p=input("Enter the new price of the book:")
#         self.price=p
#         print("New price is",p)
#
#     def settitle(self):
#         t=input("Enter the new book title:")
#         self.title=t
#         print("New title is",t)
#
# b1=Book()
# b1.getauthor()
# b1.getprice()
# b1.gettitle()
# b1.setprice()
# b1.settitle()
# b1.setauthor()
#
# b2=Book()
# b2.getauthor()
# b2.getprice()
# b2.gettitle()
# b2.setprice()
# b2.settitle()
# b2.setauthor()

#Q3
# class Circle:
#     def __init__(self):
#         self.r=int(input("Enter radius:"))
#
#     def area(self):
#         print("Area:",self.r*self.r)
#
#     def perimeter(self):
#         import math
#         print("Perimeter:",2*math.pi*self.r)
#
# r1=Circle()
# r1.area()
# r1.perimeter()

#Q4
# class Account:
#     def __init__(self):
#         print("Enter details")
#         self.a=int(input("Enter account number:"))
#         self.an=input("Account name:")
#         self.b=int(input("Balance:"))
#
#     def deposit(self):
#         d=int(input("Enter the amount to be deposited:"))
#         temp=self.b
#         self.b=d+temp
#         self.showbalance()
#
#     def withdraw(self):
#         w=int(input("Enter the amount to be withdraw:"))
#         self.b=self.b-w
#         self.showbalance()
#
#     def showbalance(self):
#         print("Balance is",self.b)
#
# p1=Account()
# p2=Account()
# # p1.deposit()
# # p1.withdraw()
# # p1.showbalance()
# l=[p1,p2]
#
# for i in l:
#     print("Name is",i.an,"Account number:",i.a,"Balance:",i.b)
#
# for i in l:
#     i.showbalance()

