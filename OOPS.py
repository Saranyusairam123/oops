#oops- A class contains attributes or variables and methods or functions that can manipulate the data
#A class is the blueprint of an object
#An object is an Initiation of the class
#Methods are functions define inside the body of the class
#Four pillars of OOPS
#Polymorphism- In polymorphism we have four types 1.operator overloading 2. operating overiding 3.method overloading 4.Method overiding
#Inheritence-1. Single inheritence 2.Multiple inheritence 3. Multilevel inheritence
#encapcilation-combine multiple units into single unit
#it has three types public data, _private data, _protected data
#abstraction- Hiding unecessary information from user is known it as abstraction
#if a class contain one or more than one abstract method then it is called abstract class
#abstract method- if the method is declared without implementation is called abstract methoding


#oops syntax
'''class Details:
    name="Pooja"
    age=27
    place="vja"
    def display(self):
        print(self.name, self.age, self.place)
a=Details()
a.display()
'''
#object instantiation

'''class details:
    def data(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=details()
a.data("saranyu", 17,"jpt")
a.display()
print(dir(a))
b=details()
b.data("tarun",23,"vja")
b.display()'''

#object initialization
'''class details():
    #creating a constructor
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=(input("enter the name:"))
b=int(input("enter the age"))
c=(input("enter the place"))
d=details(a,b,c)
d.display()
'''

'''class details():
    #creating constructor
    def __init__(self):
        self.name=input("name")
        self.age=int(input("age"))
        self.place=input("place")
    def display(self):
        print(self.name,self.age,self.place)
a=details()
a.display()'''

#diff b/w _ and __
#we generally used it for private variable that is when ever we use double reading we use our  our python intepretor treats it special
#to avoid name conflicts with method and inner classes

'''class Employee():
    def __init__(self):
        self.name="pooja"
        self._mailid="pooja@codegnan.com"
        self.__salary=10000#private variable
a=Employee()
print(a.name)
print(a._mailid)
print(a._Employee__salary)'''


class Employee1():
    def __init__(self):
        self.name="sai"
        self._mailid="sai@codegnan.com"
        self.__salary=10000#private variable
a=Employee1()
print(a.name)
print(a._mailid)
print(a._Employee1__salary)


class Employee2():
    def __init__(self):
        self.name="ram"
        self._mailid="ram@codegnan.com"
        self.__salary=10000#private variable
a=Employee2()
print(a.name)
print(a._mailid)
print(a._Employee2__salary)




class Employee3():
    def __init__(self):
        self.name="saranyu"
        self._mailid="saranyu@codegnan.com"
        self.__salary=10000#private variable
a=Employee3()
print(a.name)
print(a._mailid)
print(a._Employee3__salary)














































































































