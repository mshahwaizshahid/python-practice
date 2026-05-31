Marks= []

a=int(input("Enter Mark 1:"))
Marks.append(a)

b=int(input("Enter Mark 2:"))
Marks.append(b)
1
c=int(input("Enter Mark 3:"))
Marks.append(c)

d=int(input("Enter Mark 4:"))
Marks.append(d)

e=int(input("Enter Mark 5:"))
Marks.append(e)



f=int(input("Enter Mark 6:"))
Marks.append(f)
g=int(input("Enter Mark 7:"))
Marks.append(g)

print(sorted(Marks))
print("Sum of Marks",sum(Marks))



#with for loop



Marks2 = []

n2 = int(input("How many marks do you want to enter? "))

for i in range(n2):
    mark = int(input(f"Enter Mark {i+1}: "))
    Marks2.append(mark)

print("Sorted Marks:", sorted(Marks2))
print("Sum of Marks:", sum(Marks2))
