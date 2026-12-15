def myfunc1():
    x=100
    def myfunc2():
        nonlocal x #It runs towards the outer function of the current thing
        x=200
        return x
    myfunc2()
    return x

print(myfunc1())