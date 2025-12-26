# #conventional way
# l = []
# n= int(input("enter the n:"))
# for i in range(1,n+1):  
#     l.append(i)
# print(l)

# #list comprehension way
# n = int(input("enter the n:"))
# l = [i for i in range(1,n+1)]
# print(l)

# evenno
#coventinal way
# def get_even_list(n):
#     l=[]
#     for i in range(n+1):
#         if n%2==0:
#             l.apeend(i)
#     return
# #list comphrension
# def get_even_list(n):
#     return [i for i in range(n+1) if n%2==0]

# #lambda rxpression
# get_even_list=lambda n : [i for i in range(n+1) if n%2==0 ]

# print(get_even_list(int(input("enter the n:"))))

#conventional way
def get_count_list(n):
    l=[]
    for i in n:
        if type(i) in (int,float,bool):
            l.append(i)
        else:
            l.append(len(i))
    return l

#list comprehension
def get_count_list(n):
    return [1 if type(i) in (int,float,bool) else len(i) for i in n]

#lambda Expression 
get_count_list = lambda n : [1 if type(i) in (int,float,bool) else len(i) for i in n]

n=eval(input("entert the list:"))
print(get_count_list) 