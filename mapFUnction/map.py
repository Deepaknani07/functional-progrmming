l = [10,20,30,40,50]

n=map(lambda i:i*i,  l)

print(l)
print(list(n))



l = [10,20,30,40,50]

n=map(lambda i:i*1,  l)

print(l)
print(list(n))

l=[10,20,30,40,50]
from math import factorial
n=map(lambda i:factorial(i),l)
print(l)
print(list(n))