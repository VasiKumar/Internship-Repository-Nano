x=200
print("1",id(x))
def myfunc():
    global x
    x=300
    print("2",id(x))
    print("3",id(x))
    
myfunc()
print(x)
print("4",id(x))
x=3
print("5",id(x))