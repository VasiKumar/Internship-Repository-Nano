def changecase(func):
    def mfx():
        return func().upper()
    return mfx

def greeting(func):
    def mfx():
        return "Hello" + func() + "Have a good day"

    return mfx

# @changecase
# @greeting
def myfunction():
    return " Basistha "


print(changecase(greeting(myfunction))())
#print(myfunction())