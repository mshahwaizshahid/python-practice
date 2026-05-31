from functools import reduce
#Map function

l=[1,2,3,4,5]
sqaure = lambda x:x*x
sqList= map(sqaure,l)
print(list(sqList))

#filter Function

def even(x):
    if(x%2==0):
        return True
    else:
        return False
onlyEven=filter(even,l) 
print(list(onlyEven))   

#Reduce Function
def sum(a,b):
    return a+b
print(reduce(sum,l))

multiply= lambda x,y:x*y
print(reduce(multiply,l))

#format use
name=input("Enter your name : ") 
marks=int(input("Enter your marks: "))
phoneNum=int(input("Enter phone number: "))

s= "The name of the student is {} and its maraks are {} and its phone number is {}".format(name,marks,phoneNum)
print(s)


#list of only divisble by 5
lList=[234,12,25,50,90,78,67,55,] 
def divd5(n):
    if(n%5==0):
        return True
    else:
        return False
divisibleBy5=filter(divd5,lList)    
print(list(divisibleBy5))

#maximunm form list
gList=[234,52,34,25,5,]
def greater(a,b):
    if(a>b):
        return a
    else:
        return b
maxNum=reduce(greater,gList)
print(maxNum)