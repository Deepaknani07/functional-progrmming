def is_even(x): #conventional way
    return x%2 == 0

n= int(input("enter the number:"))
print(is_even(n))

#lambda expression
is_even = lambda x :x%2 == 0
n = int(input("enter the number:"))
print(is_even(n))

#lambda expression without ref
n = int(input("enter the number: "))
print((lambda x : x%2==0)(n))

