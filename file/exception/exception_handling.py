try:
    a=int(input("Enter number:"))
    print(a)
except Exception as e:
    print(e)    

print("Thank You !")    

#raising excaption

x= int(input("Enter number 1: "))
y= int(input("Enter number 2: "))

if(y == 0):
    raise ZeroDivisionError("Hey our program is not meant to divide number by 0")
else:
    print(f"{x} is divided by {y} = ", x/y)


