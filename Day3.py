
# function (user defined)
def greeting ():
    print("welcome")
    print("to")
    print("class")
greeting()



# use of function to call name
def greeting():
    print("welcome")
    print("to")
    print("class")
    print("Mrunal")
greeting()    



def greeting(name):
    print("welcome")
    print("to")
    print("class")
    print(name)
greeting("a")    



# even odd find 
def even_odd(num):
    if num %2 == 0:
        print("Number is Positive")
    else:
         print("Number is Negtive")
even_odd(10)         



# redius (area of circle)
def area(redius):
    pi = 3.14
    circle_area=pi *(redius * redius)
    print("area of circle is : ",circle_area)
area(3)



# area of rectangle
def rect(length):
    area = length*width
    print("area of rect is ",area)
rect(8,2)



# addition of two number
def add(num1,num2):
    add=num1+num2
    print("addition of two number is :",add)
add(1,1)



# square
def sq(num):
    square=num*num
    print("square is",square)
sq(5)    



# return stmt
def sq(num):
    return num*num
result = sq(3)
print(result)



# create function to the factorial
def fact(n):
    if n==1:
        return 1
    return n*n-1
result=fact(5)
print(result)


# built in function
list =[10,20,30]
print(len(list))
print(min(list))
print(max(list))



# by using string
str="M r u n a l"
print(len(str))
print(min(str))
print(max(str))


# by using lambda function 
#addition
add = lambda a,b: a+b
print(add(5,8))


# subtraction
sub = lambda a,b: a-b
print(sub(2,1))


# multaplication
mul = lambda a,b: a*b
print(mul(2,2))



    
    
