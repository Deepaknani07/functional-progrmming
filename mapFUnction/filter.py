l=[1,2,3,4,5]
n = filter(lambda n: n%2==0,l)
print(l)
print(list(n))

names = ['arnab','sinchana','junaid','deepak','chiranth','chandana']

n=filter(lambda name: name.startswith("c") ,names)
print(n)

print(list(n))