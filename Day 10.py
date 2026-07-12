
# file handling
f=open("hello.txt","r")
data=f.read()
print(data)
f.close()


# given range to access data
f=open("hello.txt","r")
data=f.read(5)
print(data)
f.close()


# access single line
f= open("hello.txt","r")
data=f.readline()
print(data)
f.close()


# access multiple lines
f= open("hello.txt","r")
data=f.readline()
print(data)
data1=f.readline()
print(data1)
f.close()

# access all text fotmat to list format
f= open("hello.txt","r")
data=f.readlines()
print(data)
f.close

# write function
f= open("hello.txt","w")
data=f.write("this line will add to your file")
print(data)
f.close()


# append function
f= open("hello.txt","a")
data=f.write("\n append data")
print(data)
f.close()


