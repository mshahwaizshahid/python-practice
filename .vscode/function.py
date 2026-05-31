
def avg():

    avg1=int(input("Enter number 1 for average: "))
    avg2=int(input("Enter number 2 for average: "))
    avg3=int(input("Enter number 3 for average: "))

    average=(avg1+avg2+avg3)/3
    print(average)
    return average

a= avg()
print(a)
print("Thank you")
avg()
print("Thank you")



nam= input("Please enetr you name: ")
#function Defination
def greet():
    print(f"Good Day {nam}")

#function call
greet()
greet()



#function with argument
def greet2(nam, ending):
    print("Good Aftarnoon " +nam)
    print(ending)
   

greet2(nam,"Thank you")
greet2(nam,"Thanks")



#function with default argument
def greet2(nam, ending="Thank YOU"):
    print("Good Aftarnoon " +nam)
    print(ending)
   

greet2(nam,)
greet2(nam,"with value Thank You")