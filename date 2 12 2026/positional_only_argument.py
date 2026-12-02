#Positional Argument-
def showname(name,/):
    print("Hello", name)

showname(name="uma")

#Will not work as keyword argument is now allowed as / is in parameter in the code.
# def showname(name,/):
#     print("Hello", name)

# showname(name="uma")