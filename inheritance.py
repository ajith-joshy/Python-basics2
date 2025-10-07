#Single inheritance
class Parent:
    def __init__(self):
        print("In Parent class")
    def m1(self):
        print("in method m1")
    def m2(self):
        print("in method m2")

class Child(Parent):
    #we redefine the function that is already defined inside parent
    #inorder to modify or extend the functionality of parent in child class
    def m1(self):
        super().m1()    #To access the parent function m1() in child class
        print('in child class')
    def m3(self):
        print('in method m3')

c=Child()
c.m1()
c.m2()
c.m3()