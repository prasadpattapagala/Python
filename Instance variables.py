'''class student:
    def __init__(self,name,rollno):
        #1.Instance Variables created inside constructor using self
        self.name=name
        self.rollno=rollno
        print("Inside Constructor:")
        print("Name:",self.name)
        print("Rollno:",self.rollno)

    def update_marks(self,marks):
        #2.Instance Variables created/modified inside instance method using self
        self.marks=marks
        print("\nInside Instance Method:")
        print(f"{self.name}'s Marks Updated to:",self.marks)

#Creating object of student
s1=student("Bala Raju",217)
#3.Accessing and modifying instance variables from outside the class using object reference
print("\nOutside of class:")
print("Name (before):",s1.name)

#Modifying instance variable
s1.name="Raju Bhai"
print("Name (after):",s1.name)

#Calling instance method to add/update marks
s1.update_marks(90)

#Accessing newly added instance variable (marks) from outside
print("Marks (Outside):",s1.marks)

del self.variableName

class Employee:
    def __init__(self,name,emp_id):
        self.name=name
        self.emp_id=emp_id
        self.salary=50000 # extra variable to show deletion
        print("Constructor Initialized:")
        print(self.__dict__)

    def remove_salary(self):
        #1.Deleting instance variable within the class del self.salary
        del self.salary
        print("\nAfter deleting 'salary' within class:")
        print(self.__dict__)

#Create object
e1=Employee("Puspha",217)

#2.Deleting instance variable from outside of the class
del e1.emp_id
print("\nAfter deleting 'emp_id' from outside the class:")
print(e1.__dict__)

# Call method to delete 'salary' from within the class
e1.remove_salary()'''


class Test:
    x=10
    def __init__(self):
        self.y=20

t1=Test()
t2=Test()
print("t1:",t1.x,t1.y)
print("t2:",t2.x,t2.y)
Test.x=888
t1.y=999
print("t1:",t1.x,t1.y)
print("t2:",t2.x,t2.y)

class student:
    #static (class) variable
    college_name="Aditya College"

    def __init__(self):
        student.college
