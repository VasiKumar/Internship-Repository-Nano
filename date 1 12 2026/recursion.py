#Recursion- When a function calls itself is known as Recursive Function

def show(n):
    if(n==0):    #Base condition
        return
    print(n)
    show(n-1)
    print("End")

show(6)