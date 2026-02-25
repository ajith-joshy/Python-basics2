#Abstract class
# from abc import ABC,abstractmethod
# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass
#     @abstractmethod
#     def perimeter(self):
#         pass
#
# class Circle(Shape):
#     def __init__(self):
#         print("Circle details")
#         self.radius=int(input("Enter Radius:"))
#
#     def  area(self):
#         a=3.14*self.radius**2
#         print("Area is",a)
#
#     def perimeter(self):
#         p=2*3.14*self.radius
#         print("Perimeter is",p)
# c=Circle()
# c.area()
# c.perimeter()
#
# class Rectangle(Shape):
#     def __init__(self):
#         print("Rectangle details")
#         self.length = int(input("Enter Length:"))
#         self.breadth=int(input("Enter Breadth:"))
#     def area(self):
#         a = self.length*self.breadth
#         print("Area is", a)
#
#     def perimeter(self):
#         p =2*(self.length+self.breadth)
#         print('Perimeter is',p)
# r=Rectangle()
# r.area()
# r.perimeter()

#Q2
# from abc import ABC,abstractmethod
# class Employee(ABC):
#     def __init__(self):
#         self.id=int(input("Enter Employee id:"))
#         self.name=input("Enter name:")
#         self.age=int(input("Enter age:"))
#     @abstractmethod
#     def get_salary(self):
#         pass
#
# class Fixed_salary(Employee):
#     def __init__(self):
#         Employee.__init__(self)
#         self.ms=int(input("Enter monthly salary:"))
#     def get_salary(self):
#         print("Salary is",self.ms)
#
# class Hourly_salary(Employee):
#     def __init__(self):
#         Employee.__init__(self)
#         self.hours=int(input("Enter no of working hours:"))
#         self.rate=int(input("Enter the rate of 1 working hour:"))
#     def get_salary(self):
#         print("Salary is",self.hours*self.rate)
#
# l=[]
# while True:
#     print("PAYROLL APP")
#     print("1.Add Employee")
#     print("2.Salary details")
#     print("3.Exit")
#     ch=int(input('Enter choice:'))
#     if ch==1:
#         option = int(input('Choose 1 for fixed salary employee and 2 for hourly salary based employee:'))
#         if option == 1:
#             e=Fixed_salary()
#             l.append(e)
#         elif option == 2:
#             e=Hourly_salary()
#             l.append(e)
#         else:
#             print("Employeee does not exist")
#     elif ch==2:
#         emp_id=int(input("Enter id:"))
#         for i in l:
#             if i.id==emp_id:
#                 i.get_salary()
#                 break
#     else:
#         exit()

#Multilevel inheritance
# class Person:
#     def __init__(self):
#         self.name=input("Enter name:")
#     def display_name(self):
#         print("Name:",self.name)
#
# class Employee(Person):
#     def __init__(self):
#         Person.__init__(self)
#         self.id=int(input('Enter employee id:'))
#     def display_id(self):
#         print('Employee id:',self.id)
#
# class Manager(Employee):
#     def __init__(self):
#         Employee.__init__(self)
#         self.dept=input("Enter department:")
#     def display_dept(self):
#         print("Department:",self.dept)
#
# m1=Manager()
# m1.display_name()
# m1.display_id()
# m1.display_dept()

#hierarchial inheritance
# class Vehicle:
#     def start_engine(self):
#         print("Engine starting...")
#
# class Car(Vehicle):
#     def __init__(self):
#         Vehicle.start_engine(self)
#     def drive(self):
#         print('Driving a car')
#
# class Motorcycle(Vehicle):
#     def __init__(self):
#         Vehicle.__init__(self)
#     def ride(self):
#         print("Riding a motorcycle")
#
# c1=Car()
# c1.drive()
# m1=Motorcycle()
# m1.ride()

#Hybrid inheritance
# class CEO:
#     def ceo_info(self):
#         print("CEO:Responsible for company strategy")
#
# class Manager(CEO):
#     def __init__(self):
#         CEO.ceo_info(self)
#     def manager_info(self):
#         print('Manager:Manages team and projects')
#
# class Employee(Manager):
#     def __init__(self):
#         Manager.manager_info(self)
#     def employee_info(self):
#         print("Employee:Works on tasks assigned")
#
# class Intern(CEO):
#     def __init__(self):
#         CEO.ceo_info(self)
#     def intern_info(self):
#         print("Intern:Assists with basic tasks")
#
# e1=Employee()
# e1.employee_info()
# e1.ceo_info()
# print()
# i1=Intern()
# i1.intern_info()
