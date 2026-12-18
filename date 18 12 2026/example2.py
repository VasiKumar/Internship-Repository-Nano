def decorator(func):
    def mfx():
        print("Good Morning")
        func()
        print("Good Night")
    return mfx

def hello():
    print("Hello GIFTIANS")

decorator(hello)()


#      OR


"""

def decorator(func):
    def mfx():
        print("Good Morning")
        func()
        print("Good Night")
    return mfx

@decorator
def hello():
    print("Hello GIFTIANS")

hello()

"""