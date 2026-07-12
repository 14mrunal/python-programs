"""
f=open("demo.txt","w")
f.write("file content")
f.close()

# r+ method (read)(by using seek)
f=open("demo.txt","r+")
f.write("abc")
f.seek(4)
data=f.read()
print(data)


# w+ method(read + write)(by using seek)
f=open("demo.txt","w+")
f.write("Mrunal Patil")
f.seek(0)
data=f.read()
print(data)


# this is the 2nd method 
with open("demo.txt","r")as f:
    data=f.read()
    print(data)


# check data present or not in the entire file
word="learning"
with open("practice.txt","r")as f:
    data=f.read()
    if word in data:
        print(f"{word} is found")
    else:
         print(f"{word} is not found")

word="language"
with open("practice.txt","r")as f:
    data=f.read()
    if word in data:
        print(f"{word} is found")
    else:
        print(f"{word} is not found")

# user input
word=input("enter a word:")
with open("practice.txt","r")as f:
    data=f.read()
    if word in data:
        print(f"{word} is found")
    else:
         print(f"{word} is not found")

# counting lines
data= True
line_no=1
word="language"
with open("practice.txt","r")as f:
    while data:
        data=f.readline()
        if word in data:
            print(line_no)
        line_no +=1

# replace an element
with open("practice.txt","r")as f:
    data=f.read()
new_data=data.replace("c","python")
print(new_data)
with open("practice.txt","w")as f:
    f.write(new_data)
f=open("practice.txt","w+")# read and write


# mearge two files
with open("demo.txt","r")as f1,open("practice.txt","r")as f2:
    data1=f1.read()
    data2=f2.read()
with open("merge.txt","w")as f3:
    f3.write(data1+"\t"+data2) # \t sapce data # \n next line data print data

# copy files
with open("merge.txt","r")as f1:
    data=f1.read()
    
with open("copy.txt","w")as f3:
     f3.write(data)
"""     
    




    

