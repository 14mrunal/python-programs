"""
# python string data type
str="name"
print(type(str))
a="123"
print(type(a))
b=123
print(type(b))

# multiple line show in one line
a='welcome to class "python"'
print(a)
b="welcome to class'python'"
print(b)

# using\
a='welcome to class \"python\"'
print(a)

# bt using unwanted space (space remove by using strip)
str="  Hello world"
print(str)
print(str.strip())

# remove space
def space(name):
    new_name= name.strip()
    print(new_name)
space(input("Mrunal"))


# by using split function
str="python is a programming language"
print(str.split())

# use -
str="python-is -a-programming-language"
print(str.split("is-a-"))

#  012345678910
a="Hello World"
print(a[3])
print(a[6])
print(a[-1])
print(a[-6])
print(a[12])

# by using index access specific element(scilicing )
a= "Hellow World"
print(a[7:12])

a="Hellow world"
print(a[:])

a="Hellow World"
print(a[::-1])

a="Hellow World"
print(a[-6:-1])

# string concatnation
s1="Mrunal"
s2="Patil"

full_name=s1+s2
print(full_name)

# space
s1="Mrunal"
s2="Patil"

full_name=(s1 * 3)
print(full_name)

# pypypython
str="python"
new= str[0:2]*2
print(new)
print(new+str)

# string mothods
str="python programming language"
print(str.upper())
print(str.lower())
print(str.count("g"))
print(str.find("m"))
print(str.title())
"""

































