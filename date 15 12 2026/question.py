def myfunc1():
    x=100
    print("Myfunc1: ",id(x))
    def myfunc2():
        nonlocal x #It runs towards the outer function of the current thing
        x=200
        print("myfunc2 :",id(x))
      
        def myfunc3():
            nonlocal x #It runs towards the outer function of the current thing
            x=300
            print("Myfunc: ",id(x))

        myfunc3()
    
    myfunc2()
    return id(x),x
   

print(myfunc1(),)