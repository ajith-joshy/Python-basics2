# class Person:
#     def __init__(self):
#         self.name=input("Enter name:")
#         self.age=int(input("Enter age:"))
#     def show(self):
#         print(self.name)
#         print(self.age)
#
# class Student(Person):
#     def __init__(self):
#         super().__init__()  #calls init defined in parent
#         Person.show(self)     or  #used for multiple inheritance
#          Person.__init__(self)    #""
#         self.roll_no=int(input("Enter roll no:"))
#         self.course=input("Enter course:")
#     def show(self):
#         super().show()  #calls show() defined in parent
#         print(self.roll_no)
#         print(self.course)
#
# s=Student()
# s.show()    #calls show() function defined in child class

#Q1
# class Company:
#     def __init__(self):
#         self.c = input("Enter company name:")
#     def show_company(self):
#         print("Company:",self.c)
#
# class Employee(Company):
#     def __init__(self):
#         print("Enter the details")
#         super().__init__()
#         self.name=input("Enter your name:")
#         self.age=int(input("Enter age:"))
#         self.id=int(input("Enter your employee id:"))
#         self.salary=int(input("Enter salary:"))
#     def get_salary(self):
#         print("Salary:",self.salary)
#
# e=Employee()
# e.show_company()
# e.get_salary()

#Q2 - Multiple inheritance
# class Hospital:
#     def __init__(self):
#         self.h=input("Enter hospital name:")
#     def show_hospital(self):
#         print("Hospital:",self.h)
#
# class Department:
#     def __init__(self):
#         self.dept_name=input("Enter department name:")
#     def show_department(self):
#         print("Department:",self.dept_name)
#
# class Patient(Hospital,Department):
#     def __init__(self):
#         Hospital.__init__(self)
#         Department.__init__(self)
#         self.name=input("Enter name:")
#         self.age=int(input("Enter your age:"))
#         self.gender=input("Enter your gender:")
#         self.adm_date=input('Enter your admission date:')
#         self.bed_no=int(input("Enter your bed no:"))
#         self.dis_date=" "
#     def set_discharge(self):
#             self.dis_date = input("Enter discharge date:")
#     def full_summary(self):
#         Hospital.show_hospital(self)
#         Department.show_department(self)
#         print("Name:",self.name)
#         print("Age:", self.age)
#         print("Gender:", self.gender)
#         print("Admission date:", self.adm_date)
#         print("Bed_no:", self.bed_no)
#         if self.dis_date!=" ":
#             print("Discharge date:",self.dis_date)
#         else:
#             print("not yet discharged")
#
# p1=Patient()
# p1.full_summary()
# p1.set_discharge()
# p1.full_summary()

#Q2
class Category:
    def __init__(self):
        self.category=input('Enter category name:')
    def show_category_info(self):
        print("Category is",self.category)

class Product(Category):
    def __init__(self):
        Category.__init__(self)
        self.product_name=input("Enter the product name:")
        self.price=int(input("Enter price:"))
        self.quantity=int(input('Enter the required quantity in kg:'))
    def show_product_info(self):
        print("Product name:",self.product_name)
        print("Price:",self.price)
        print("Quantity:",self.quantity)
        Category.show_category_info(self)
    def total_price(self):
        print("total price is",self.price*self.quantity)

c1=Product()
c1.show_product_info()
c1.total_price()
