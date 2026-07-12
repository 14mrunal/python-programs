'''
# remove duplicate values
numbers=[10,20,50,20,100,25,60,10]
unique=[]
for i in numbers:
    if i not in unique:
        unique.append(i)
print(unique)        

# tuples data type and it's operations
tupel1=[10,20,50,20,100,25,60,10]
tupel2=("m","h","f","r","s","g")
tupel3=(2,"a","b",60,"c",96,8)
print(tupel1[-2])
print(tupel1[2:6])
print(tupel1[1:-2])

print(max(tupel2))
print(min(tupel2))
print(len(tupel1))
print(sum(tupel1))
print(tupel.count(10))
print(tupel[1])

# tupel packing & unpacking

student=("name",20,85)  # unpacking
name,age,marks = student
print(name)
print(age)
print(marks)


a,b,c,d=19,17,15,12
print(a)

# swpping 2 element
a=10
b=20
a,b = b,a
print(a,b)

student=("name",20,85)
name,*b=student
print(name)
print(b)

t=[10,20,50,20,100,25,60]
a,*b,c=t
print(a)
print(b)
print(c)

a,b,*c=t
print(a)
print(b)
print(c)

# tupel concatnation
tup1=(10,20,50,20,100,25,60,10)
tup2=("m","h","f","r","s","g")
print(tup1+ tup2)
print(tup1.count(10))
print("s" in tup2)

search=int(input("Enter a number:"))
if search in tup1:
    print("Number is present")
else:
    print(" Number is not present")

# tuple comparision
num=(i for i in range(1,101))
print(num)
print(tuple(num))

# nested tupel
t=((1,2,3),(4,5,6))
print(t[-1])
print(t[1][1])
'''













