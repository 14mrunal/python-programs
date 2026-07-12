"""
# dictonary and its operations
student={"name":"A","age":25,"year":"FY"}
print(student["name"],["Anuu"])
print(student.get("name"))
print(student.get("add"))

# update method
student["year"]="SY"
print(student)

student["add"]="Kolhapur"
print(student)

student.update({"phone no": 7083350104,"Dept":"AIML"})
print(student)

# search an element by using membership operator
print("age" in student)

# find the keys of dictonary
print(student.keys())

# find the values of dictonary
print(student.values())

# find the items of dictonary
print(student.items())

# by using pop function remove an element
print(student.pop("year"))
print(student.popitem())
print(student.popitem())

print(student.clear())
print(student)

(del student["Dept"])
print(student)


# create a employee dictonary
emp={"name":"a","emp_id":101,"age":25,"Dept":"aiml"}
print(emp)

# add an element in dictonary
emp.update({"company":"platominds pvt.ldt"})
print(emp)

# using for loop access one by one element
for key in emp:
    print(key)

for values in emp.values():
    print(values)

for key, values in emp.items() :
    print(key,values)


# nested dictonary

info={101:{"name":"A","age":25,"Dept":"AIML"},102:{"name":"B","age":25,"Dept":"CSE"}}
print(info)

print(info[101])
print(info[101]["name"])
print(info[101]["Dept"])
print(info[101]["age"])

print(info[102])
print(info[102]["Dept"])
print(info[102]["age"])
print(info[102]["name"])
"""








































































