Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

= RESTART: C:/Users/balar/OneDrive/Desktop/Python/Instance variables.py
Inside Constructor:
Name: Raju
Rollno: 101

= RESTART: C:/Users/balar/OneDrive/Desktop/Python/Instance variables.py
Inside Constructor:
Name: Raju
Rollno: 101

Outside of class:
Name (before): Raju
Name (after): Raju Bhai

Inside Instance Method:
Raju Bhai's Marks Updated to: 90
Marks (Outside): 90

= RESTART: C:/Users/balar/OneDrive/Desktop/Python/Instance variables.py
Inside Constructor:
Name: Raju
Rollno: 217

Outside of class:
Name (before): Raju
Name (after): Raju Bhai

Inside Instance Method:
Raju Bhai's Marks Updated to: 90
Marks (Outside): 90

= RESTART: C:/Users/balar/OneDrive/Desktop/Python/Instance variables.py
Inside Constructor:
Name: Bala Raju
Rollno: 217

Outside of class:
Name (before): Bala Raju
Name (after): Raju Bhai

Inside Instance Method:
Raju Bhai's Marks Updated to: 90
Marks (Outside): 90

= RESTART: C:/Users/balar/OneDrive/Desktop/Python/Instance variables.py
Inside Constructor:
Name: Bala Raju
Rollno: 217

Outside of class:
Name (before): Bala Raju
Name (after): Raju Bhai

Inside Instance Method:
Raju Bhai's Marks Updated to: 90
Marks (Outside): 90
Traceback (most recent call last):
  File "C:/Users/balar/OneDrive/Desktop/Python/Instance variables.py", line 32, in <module>
    del self.variableName
NameError: name 'self' is not defined

= RESTART: C:/Users/balar/OneDrive/Desktop/Python/Instance variables.py
Traceback (most recent call last):
  File "C:/Users/balar/OneDrive/Desktop/Python/Instance variables.py", line 34, in <module>
    class Employee:
  File "C:/Users/balar/OneDrive/Desktop/Python/Instance variables.py", line 49, in Employee
    e1=Employee("Puspha",217)
NameError: name 'Employee' is not defined

= RESTART: C:/Users/balar/OneDrive/Desktop/Python/Instance variables.py
Constructor Initialized:
{'name': 'Puspha', 'emp_id': 217, 'salary': 50000}

After deleting 'emp_id' from outside the class:
Traceback (most recent call last):
  File "C:/Users/balar/OneDrive/Desktop/Python/Instance variables.py", line 54, in <module>
    print(e1,__dict__)
NameError: name '__dict__' is not defined. Did you mean: '__doc__'?

= RESTART: C:/Users/balar/OneDrive/Desktop/Python/Instance variables.py
Constructor Initialized:
{'name': 'Puspha', 'emp_id': 217, 'salary': 50000}

After deleting 'emp_id' from outside the class:
{'name': 'Puspha', 'salary': 50000}

After deleting 'salary' within class:
{'name': 'Puspha'}
>>> 
= RESTART: C:/Users/balar/OneDrive/Desktop/Python/Instance variables.py
Constructor Initialized:
{'name': 'Puspha', 'emp_id': 217, 'salary': 50000}

After deleting 'emp_id' from outside the class:
{'name': 'Puspha', 'salary': 50000}

After deleting 'salary' within class:
{'name': 'Puspha'}
Traceback (most recent call last):
  File "C:/Users/balar/OneDrive/Desktop/Python/Instance variables.py", line 58, in <module>
    e1.remove_name()
AttributeError: 'Employee' object has no attribute 'remove_name'
>>> 
= RESTART: C:/Users/balar/OneDrive/Desktop/Python/Instance variables.py
Constructor Initialized:
{'name': 'Puspha', 'emp_id': 217, 'salary': 50000}

After deleting 'emp_id' from outside the class:
{'name': 'Puspha', 'salary': 50000}

After deleting 'salary' within class:
{'name': 'Puspha'}
