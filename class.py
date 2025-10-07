#class Definition
class Person:   #__init__ is a constructor method to create and initialize objects of a class
    def __init__(self,n,a):
        self.name=n #initializes name attribute of current object
        self.age=a  #initializes age attribute of current object

    def show(self): #self represents the current instance/object
        print(self.name,self.age)

p1=Person('Arun',23)    #creates p1 object of class Person
                              #it automatically calls __init__ defined inside the class Person

p2=Person('Amal',25)    #creates p2 object of the class Person

p1.show()                     #calls show() function using p1 object

p2.show()                     #calls show() function using p2 object


#Dynamically
class Person:  # __init__ is a constructor method to create and initialize objects of a class
    def __init__(self):
        print("Enter details")
        self.name=input("Enter name:") # initializes name attribute of current object
        self.age=input("Enter age:")  # initializes age attribute of current object

    def show(self):  # self represents the current instance/object
        print(self.name, self.age)

p1 = Person()  # creates p1 object of class Person
# it automatically calls __init__ defined inside the class Person

p2 = Person()  # creates p2 object of the class Person

p1.show()  # calls show() function using p1 object

p2.show()  # calls show() function using p2 object