import json
print("This is python json operations")

jsonUser = """
{
    "name" : "Pratham",
    "age" : 22,
    "skills" : ["Python", "Java"],
    "address" : {
        "city" : "USA",
        "pincode" : "200332"
    }
}
"""
# print(jsonUser)
# print(type(jsonUser))

userdict = json.loads(jsonUser)

print(userdict)

print(userdict['name'])
print(userdict['address'])