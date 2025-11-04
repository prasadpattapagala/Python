'''n=[1,2,3,4,5]
n.insert(1,888)
print(n)

n=[1,2,3,4,5]
n.insert(10,777)
n.insert(-10,999)
print(n)

order1=["Chicken","Mutton","Fish"]
order2=["RC","KF","FO"]
order1.extend(order2)
print(order1)

order=["Chicken","Mutton","Fish"]
order.extend("Mushroom")
print(order)

n=[10,20,10,30]
n.remove(10)
print(n)

n=[10,20,30,40]
print(n.pop())
print(n.pop())
print(n)

n=[]
print(n.pop())

n=[10,20,30,40]
n.reverse()
print(n)

n=[20,5,15,10,0,331]
n.sort(reverse=False)
print(n)

s=["Dog","Banana","Cat","Apple"]
s.sort()
print(s)

#Using mathematical operators for List Objects:
a=[10,20,30]
b=[40,50,60]
c=a+b;
print(c)

x=[10,20,30]
y=x*3
print(y)

print("PUSPHA WILD FIRE")

n=[10,20,30,40]
print(10 in n)
print(60 not in n)

n.clear()
print(n)

#Nested List:
n=[[10,20,30],[40,50,60],[70,80,90]]
print(n)
print("Elements by row wise:")
for r in n:
    print(r)
print("Elements by matrix style:")
for i in range(len(n)):
      for j in range(len(n[i])):
          print(n[i][j],end=' ')
      print()

#Tuple:
t=(10)
print(t)
print(type(t))

t=(10,)
print(t)
print(type(t))

t=()
print(t)
print(type(t))
          
t=10,20,30,40
print(t)
print(type(t))
          
t=10
print(t)
print(type(t))
          
t=10,
print(t)
print(type(t))
          
t=(10)
print(t)
print(type(t))
t=(10,)
print(t)
print(type(t))
          
t=(10,20,30,40)
print(t)
print(type(t))

t=(10,20,30,40,50,60)
print(t[0])
print(t[-1])
print(t[100])'''

t1=(10,20,30)
t2=(40,50,60)
t3=t1+t2
print(t3)

#sorted:
t=(40,10,30,20)
t1=sorted(t)
print(t1)
print(t)


          
