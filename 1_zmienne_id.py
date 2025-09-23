a=b=10
c=10

print(id(a), id(b), id(c))
a = 20
print(id(a), id(b), id(c))

a=b=[1,2,3]
c=[1,2,3]

print(id(a), id(b), id(c))
a.append(4)
print(id(a), id(b), id(c))

y = 1
print(id(y))
y = y + 1
y = y - 1
print(id(y))
y = y + 12345678 
y = y - 12345678 

print(id(y))
