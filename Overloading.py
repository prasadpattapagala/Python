# Operator Overloading:(+)
'''class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        
    def __add__(self,other):
        return Point(self.x + other.x,self.y + other.y)
        
    def __str__(self):
        return f"({self.x},{self.y})"
p1=Point(1,2)
p2=Point(3,4)
p3=Point(0,0)
p3=p1 + p2
print(p3)'''

# (==)
'''class student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll

    def __eq__(self,other):
        return self.roll==other.roll and self.name==other.name

s1=student("Raju",217)
s2=student("Balu",217)

print(s1==s2)'''

#Method Overloading:
  # Default:
'''class Demo:
    def greet(self,name=None):
        if name:
            print(f"Hello,{name}!")
        else:
            print("Hello!")
obj = Demo()
obj.greet()
obj.greet("MAHESH")'''

# Variable Length:
'''class calculator:
    def add(self,*args):
        return sum(args)
c=calculator()
print(c.add(2))
print(c.add(2,3))
print(c.add(1,2,3))'''


# Constructor Overloading:
'''class student:
    def __init__(self,name=None,age=None):
        if name and age:
            print(f"Name: {name},Age: {age}")
        elif name:
            print(f"Name: {name}")
        else:
            print("No details")
s1=student()
s2=student("ALlU ARJUN")
s3=student("LUCKY",44)'''

'''x=10/0
print("cannot divide by zero!")
try:
    num=int(input("Enter a number:"))
    print(f"You Entered: {num}")
except valueError:
    print("That's not a valid number! Please enter an integer.")
    print("Program continues after the try-except block.")'''

'''try:
    num=int(input("Enter a number:"))
    print(10/num)
except ZeroDivisionError:
    print("Cannot divide by zero!")
except valueError:
    print("Invalid input")
else:
    print("NO exceptions occurred!")
finally:
    print("Execution completed!")'''


class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        
    def __sub__(self,other):
        return Point(self.x - other.x,self.y - other.y)
        
    def __str__(self):
        return f"({self.x},{self.y})"
p1=Point(6,2)
p2=Point(7,4)
p3=Point(0,0)
p3=p2 - p1
print(p3)


