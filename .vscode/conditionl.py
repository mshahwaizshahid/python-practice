#maximumx number 
num1=int(input("Enter number:"))
num2=int(input("Enter number:"))
num3=int(input("Enter number:"))
num4=int(input("Enter number:"))

maximumx=num1
if (num2>maximumx):
    maximumx=num2
elif(num3>maximumx):
    maximumx=num3
elif(num4>maximumx):
    maximumx=num4
print("maximumximun number is :",maximumx)            

# other method for maximumx number

n1=int(input("Enter numnber"))
n2=int(input("Enter numnber"))
n3=int(input("Enter numnber"))
n4=int(input("Enter numnber"))

if(n1>n2 and n1>n3 and n1>n4):
    print("maximum number is :",n1)
if(n2>n1 and n2>n3 and n2>n4):
    print("maximum number is :",n2)
if(n3>n2 and n3>n1 and n3>n4):
    print("maximum number is :",n1)
if(n4>n2 and n4>n3 and n4>n1):
    print("maximum number is :",n1)

