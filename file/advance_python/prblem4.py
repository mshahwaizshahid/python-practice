#Zeror division error 
try:
    a=int(input("Enter number 1:"))
    b=int(input("Enter number 2:"))
    a/b

except ZeroDivisionError as e:
    print("infinite")    