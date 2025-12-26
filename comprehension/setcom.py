# def get_set(m,n): conventional way
#     s = set()
#     for i in range(m,n+1):
#         if i%2==0:
#             s.add(i*i)
#         else:
#             s.add(i**3)
#         return s
# m=int(input("enter the m:"))
# n=int(input("enter the n:"))
# print(get_set(m,n))

#set comprehensions
# def get_set(m,n):
#     return{i*i if i%2==0 else i**3 for i in range(m,n+1)}


# m=int(input("enter the m:"))
# n=int(input("enter the n:"))
# print(get_set(m,n))

#using lambda

get_set = lambda m,n : {i*i if i%2==0 else i**3 for i in range(m,n+1)}

m=int(input("enter the m:"))
n=int(input("enter the n:"))
print(get_set(m,n))

