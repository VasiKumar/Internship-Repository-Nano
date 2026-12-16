import json

x={
    "name":"Basistha",
    "age":20,
    "city":"BBSR"
}
y=json.dumps(x)
print(y)
print(type(y))