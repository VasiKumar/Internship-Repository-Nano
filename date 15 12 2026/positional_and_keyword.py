def sum(*num,**numlist2):
    print(type(numlist2))
    return num[1]+numlist2["third"]

print(sum(1,2,3,first=20,second=30,third=30))