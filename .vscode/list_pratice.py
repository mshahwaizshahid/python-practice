list= ["apple", 1,"orange", "Ali", 23,"grapes",23.4,"Shahwaiz"]

#Unlike string Lists are mutable which  means when we make chnages it is permanent in list

print(list[1])
list[1]= "bananna"  


print(list[1])
print(list[1:6])
print(list[1:])
print(list[:6])
print(list[-1:-4])

# List Methods
list2= ["Shahwwaiz",49,"CGPA",3.3,"Section","FA22","Section"]
list2.append("A")


numberList= [12,4,5,8,33,9,0,3]

numberList.reverse()
print(numberList)

numberList.sort()
print(numberList)

numberList.insert(4,49)   #inserted 49 at the index 4
print(numberList)

numberList.pop(1)
print(numberList)

numberList.remove(33)
print(numberList)

value= numberList.pop(6)
print(value)



fruits= []

a=str(input("Enter fruit 1:"))
fruits.append(a)

b=str(input("Enter fruit 2:"))
fruits.append(b)

c=str(input("Enter fruit 3:"))
fruits.append(c)

d=str(input("Enter fruit 4:"))
fruits.append(d)

e=str(input("Enter fruit 5:"))
fruits.append(e)



f=str(input("Enter fruit 6:"))
fruits.append(f)
g=str(input("Enter fruit 7:"))
fruits.append(g)

print(fruits)


loopfruits= []
x=5
for x in loopfruits:
    a=input("Enter Fruit name:")
    loopfruits.append(a)
    print(loopfruits)