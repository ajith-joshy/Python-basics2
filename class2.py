#Menu driven

#Q1
# class Account:
#     def __init__(self):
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
# l=[]
# print("MENU")
# while 1:
#     print("1.Create an account")
#     print("2.Deposit amount")
#     print("3.Withdraw amount")
#     print("4.Show balance")
#     print("5.Exit")
#
#     ch=int(input("Enter the option:"))
#
#     if ch==1:
#         a=Account()
#         l.append(a)
#         print(l)
#
#     elif ch==2:
#         num=int(input("Enter the account number:"))
#         for i in l:
#             if i.a==num:
#                 i.deposit()
#                 break
#         else:
#             print("Account does not exist")
#
#     elif ch==3:
#         num = int(input("Enter the account number:"))
#         for i in l:
#             if i.a == num:
#                 i.withdraw()
#                 break
#         else:
#             print("Account does not exist")
#
#     elif ch==4:
#         num = int(input("Enter the account number:"))
#         for i in l:
#             if i.a == num:
#                 i.showbalance()
#                 break
#         else:
#             print("Account does not exist")
#
#     else:
#         exit()

#Q2
# class Book:
#     def __init__(self):
#         self.n=int(input("Enter the book no:"))
#         self.t=input("Enter the book title:")
#         self.a=input("Enter the author of the book:")
#         self.pr=int(input('Enter the price of the book:'))
#         self.pa=int(input("Enter the total number of pages in the book:"))
#         self.l=input("Enter the language:")
#         print("Added!")
#
#     def show_details(self):
#         print("Book number:",self.n)
#         print("Book title:",self.t)
#         print("Book author:",self.a)
#         print("Book price:",self.pr)
#         print("Book's number of pages:",self.pa)
#         print("Book's language:",self.l)
#
#     def update(self):
#         self.t = input("Enter the new title:")
#         self.a = input("Enter the new author:")
#         self.pr = int(input("Enter the new price:"))
#         self.pa = int(input("Enter the new number of pages:"))
#         self.l = input("Enter the new language:")
#         print("Updated!")
#
#     def delete(self):
#         l.remove(self)
#         print("Deleted!")
#
# l=[]
# print("LIBRARY OPTIONS")
# while 1:
#     print('1.Add book')
#     print('2.Show all books')
#     print('3.Show details of a particular book')
#     print('4.Update a book')
#     print('5.Delete a book')
#     print('6.Exit')
#
#     ch=int(input("Enter the option:"))
#
#     if ch==1:
#         b=Book()
#         l.append(b)
#         print(l)
#
#     elif ch==2:
#         for i in l:
#             i.show_details()
#             break
#         else:
#             print("Library is empty")
#
#     elif ch==3:
#         num=int(input("Enter the book no:"))
#         for i in l:
#             if i.n==num:
#                 i.show_details()
#                 break
#         else:
#             print("Book does not exist")
#
#     elif ch==4:
#         num=int(input("Enter the book no:"))
#         for i in l:
#             if i.n==num:
#                 i.update()
#                 break
#         else:
#             print("Book does not exist")
#
#     elif ch==5:
#         num = int(input("Enter the book no:"))
#         for i in l:
#             if i.n == num:
#                 i.delete()
#                 break
#         else:
#             print("Book does not exist")
#     else:
#         exit()

# Write a Python program using class methods and a looping menu to manage student records.
# Menu:
# 1. Add student (roll no,name, marks)
# 2. Display all students
# 3. Delete a student
# 4. Update marks of a student
# 5. Search student by name
# 6. Exit

class Student:
    def __init__(self):
        self.no=int(input("Enter roll no:"))
        self.name=input("Enter name:")
        self.marks=int(input("Enter marks:"))

    def show_details(self):
        print("roll no:",self.no)
        print("name::", self.name)
        print("marks:", self.marks)

    def delete(self):
        l.remove(self)
        print("Deleted!")

    def update(self):
        self.marks = int(input("Enter new marks:"))
        print("Updated!")

l=[]
while 1:
    print("1. Add student (roll no,name,marks)")
    print("2. Display all students")
    print("3. Delete a student")
    print("4. Update marks of a student")
    print("5. Search student by name")
    print("6.Exit")

    ch=int(input("Enter choice:"))

    if ch==1:
        s1=Student()
        l.append(s1)
        print(l)

    elif ch==2:
        for i in l:
            i.show_details()
            break

    elif ch==3:
        n=int(input("Enter roll no:"))
        for i in l:
            if n==i.no:
                i.delete()
                break
        else:
            print("Student not found")

    elif ch==4:
        n = int(input("Enter roll no:"))
        for i in l:
            if n == i.no:
                i.update()
                break
        else:
            print("Student not found")

    elif ch==5:
        na=input('Enter name:')
        for i in l:
            if na == i.name:
                print("student found")
                break
        else:
            print("Student not found")

    else:
        exit()

