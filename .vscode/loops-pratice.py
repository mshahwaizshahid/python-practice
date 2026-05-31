>

#factorial of number

number5=int(input("Enter number ofr factorial: "))
f=1
factorial=1
while(f<=number5):
    factorial*=f
    f+=1
print(factorial)    

#factorial with for loop
number6=int(input("Enter number ofr factorial: "))
product=1
for f2 in range(1,number6+1):
    product= product*f2
print(f"factorial of numner :{product}")
    



