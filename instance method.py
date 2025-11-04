# INSTANCE METHOD:
'''class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display(self):
         print('Hi',self.name)
         print('Your Marks are:',self.marks)
    def grade(self):
        if self.marks>=60:
            print('You got First Grade')
        elif self.marks>=50:
            print('You Got Second Grade')
        elif self.marks>=35:
            print('You Got Third Grade')
        else:
            print('You are Failed')
n=int(input('Enter number of students:'))
for i in range(n):
    name=input('Enter Name:')
    marks=int(input('Enter Marks'))
    s=student(name,marks)
    s.display()
    s.grade()
    print()'''

#CLASS METHOD:
'''class Test:
    count=0
    def __init__(self):
        Test.count=Test.count+1
    @classmethod
    def noOfObjects(cls):
        print('The number of objects created for test class:',cls.count)
t1=Test()
t2=Test()
Test.noOfObjects()
t3=Test()
t4=Test()
t5=Test()
Test.noOfObjects()'''
                    
#STATIC METHODS:
'''class Puspha:
    @staticmethod
    def add(x,y):
        print("The Sum value is:",(x+y))
    @staticmethod
    def sub(x,y):
        print("The Subtraction value is:",(x-y))
    @staticmethod
    def avg(x,y):
        print("The Average value is:",(x+y)/2)

Puspha.add(200,100)
Puspha.sub(200,200)
Puspha.avg(200,100)'''

#DESTRUCTOR:
'''import time
class Test:
    def __init__(self):
        print("Object Initialization")
    def __del__(self):
        print("POWER HOUSE")
t1=Test()
t1=None
time.sleep(5)
print("END OF AN APPLICATION")'''

#single inheritance:
'''class animal:
    def sound(Self):
        print("Animal sound")

class Dog(animal):
    def bark(self):
        print("Bark")

d=Dog()
d.sound()
d.bark()'''

#MULTIPLE INHERITANCE:
'''class A:
    def methodA(self):
        print("Method A")
class B:
    def methodB(self):
        print("Method B")
class C(A,B):
    pass

c=C()
c.methodA()
c.methodB()'''

#MULTILEVEL INHERITANCE:
'''class A:
    def methodA(self):
        print("A")
class B:
    def methodB(self):
        print("B")
class C(B):
    def methodC(self):
        print("C")

c=C()
c.methodA()
c.methodB()
c.methodC()'''

#Hybrid Inheritance:
class A:
    def methodA(self):
        print("A")
class B(A):
    def methodB(self):
        print("B")
class C:
    def methodC(self):
        print("C")
class D(B,C):
    pass

d=D()
d.methodA()
d.methodB()
d.methodc()

