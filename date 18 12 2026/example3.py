def changecase(func):
    def myinner():
        return func().upper()
    return myinner

# @changecase
def myfunction():
    return "Hello Basistha"

# print(myfunction())
print(changecase(myfunction)())