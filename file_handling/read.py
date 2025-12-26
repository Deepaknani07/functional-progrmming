print("start")
# file handling example
f=None
try:
    f=open('sample.txt','r')
    data = f.read()
    print(data)
except FileNotFoundError:
    print("specified file not found")
finally:
    if f:
        f.close()
        print("file closed successfully")
        
print("end")

# print("start")
# # file handling example using with
# f= open("sample.txt","r")
# data=f.read()
# print(data)
# f.close()

# print("end")