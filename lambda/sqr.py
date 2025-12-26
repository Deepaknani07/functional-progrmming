def get_sqr(n):
    return n*n

print(get_sqr(10))

get_sqr = lambda n : n*n
print(get_sqr(4))

print((lambda n : n*n)(int(input("enter the number:"))))