# reversing matrix style:
'''n=[[10,20,30],[40,50,60],[70,80,90]]
print(n)
for r in reversed(n):
    print(r)
print("elements by matrix style: ")
for i in range(len(n)-1,-1,-1):
    for j in range(len(n[i])-1,-1,-1):
        print(n[i][j],end=' ')
    print()

# Set Data structures:
s={10,20,30,40}
print(s)
print(type(s))

#set:
s={}
print(s)
print(type(s))

#update:
s={10,20,30}
l=[40,50,60,10]
s.update(l,range(5))
print(s)

#add:
s={10,20,30}
s.add(40)
print(s)

s={10,20,30}
s.add(40)
s.add(50)
print(s)

# copy:
s={10,20,30}
s1=s.copy
print(s1)

# POP:
s={40,10,30,20}
print(s)
print(s.pop())
print(s.pop())

#Remove:
s={40,10,30,20}
s.remove(30)
print(s)
s.remove(40)
print(s)

#dicard(x):
s={10,20,30}
s.discard(10)
print(s)
s.discard(50)
print(s)

#clear:
s={10,20,30}
print(s)
s.clear()
print(s)

#union:
x={10,20,30,40}
y={30,40,50,60}
print(x.union(y))
print(x|y)

#intersection:
x={10,20,30,40}
y={30,40,50,60}
print(x.intersection(y))
print(x&y)

#difference:
x={10,20,30,40}
y={30,40,50,60}
print(x-y)
print(y-x)

#symmetric_difference:
x={10,20,30,40}
y={30,40,50,60}
print(x^y)


#Dict Data Structure:
d={}
d[100]="srinu"
d[200]="Raju"
d[300]="Puspha"
print(d)


d={100:'srinu',200:'ramanaji',300:'chandu'}
print(d[100])
print(d[300])
print(d[400])


d={100:"durga",200:"prasanna",300:"shiva"}
print(d)
del d
print(d)

a=10
b=20
c=a+b
print(c)'''

def display():
    print("Hello")
display()

def sum_dif(a,b):
    c=a+b
    d=a-b
    print(c)
    print(d)
display()
sum-dif(30,20)






