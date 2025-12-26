names = ['arnab', 'sinchana','junaid','deeepak','chirnath','chandana']
print(names)
names.sort(key=lambda names : len(names), reverse= True )
print(names)
names.sort(key=lambda names : len(names) )
print(names)