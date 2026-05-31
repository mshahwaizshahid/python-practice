
#greatest among 3 number 

def great(a,b,c):

    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b

    elif(c>a and c>b):
        return c


a=int(input("Enter number 1: "))
b=int(input("Enter number 2: "))
c=int(input("Enter number 3: "))

print(f"The Gratest number is :{great(a,b,c)}")

# fahrenheit to celcius temperature
def temp(f):
    return 5*(f-32)/9

f= int(input("Enter temperature in fahrenheit: "))

print(f"Temperature in Celcius is: {round(temp(f), 2)}°C")

#recursve function to add n natural numbers
"""
sum(1)= 1
sum(2)= 1+2
sum(3)= 1+2+3
sum(4)= 1+2+3+4
sum(5)= 1+2+3+4+5
sum(6)= 1+2+3+4+5+6
sum(7)= 1++2+3+4+5+6+7
sum(8)= 1+2+3+4+5+6+7+8
sum(9)= 1+2+3+4+5+6+7+9
sum(n)= 1+2+3+4+5+6+7...n-1 + n

"""

def sum(n):
    if(n==1):
        return 1
    return sum(n-1)+n
print("Sum :",sum(4))


#star problem
"""

****
***
**
*

"""
def pattern(z):
    if(z==0):
        return  # as this function see its it will end and will not work further 
    print("*"*z)
    pattern(z-1)

k=int(input("Enter number for star: "))    
pattern(k)    


#inch to centimeter

def inch_centi(inch):
    return inch*2.54
inch=int(input("Enetr value in inch: "))
print(f"Value in centimeter is  {inch_centi(inch)}")

# remove and elemnt from list and strip it  
#strip will remover item or letter form start and end after chcking

def rem(l,word):
    n=[]
    for item in l:
        if not(item==word):
            n.append(item.strip(word))

    return n    
word=input("Enter letter for strip :")
l=["Shahwaiz","Shahid","Shahzaib","Shahnawaz","Shah"]
print(f"Updated List: {rem(l,word)}")

# multiplication of given number
t=int(input("Enter number for table: "))
def table(t):
    for s in range(1,11):
        print(f"{t}*{s}= {t*s}")
table(t)   
