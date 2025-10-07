#Method Overloading
# class A:
#     def show(self):
#         print("hi")
#
#     def show(self,a):
#         print(a)
#
#     def show(self,a,b):
#         print(a,b)
#
# a1=A()
# a1.show()
# a1.show(22)
# a1.show(22,33)

# Operator Overloading
class A:
    def __init__(self):
        self.x=int(input("Enter a number:"))

    def __add__(self,other):
        return self.x+other.x
    def __sub__(self,other):
        return self.x-other.x
    def __mul__(self, other):
        return self.x*other.x

print(10+20)    #int+int
a=A()
b=A()
print(a+b)
print(a-b)
print(a*b)