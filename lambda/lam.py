def add(a,b):  #@conventional way
    return a+b

print(add)
print(add(10,20))
print()
#lambda expression
add = lambda a,b : a+b
print(add)
print(add(45,67))
print()
#writing the lambda expression without def
print((lambda a,b : a+b)(100,200))