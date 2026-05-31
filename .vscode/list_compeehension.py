myList=[1,3,4,5,6]
squaredList=[]
for i in myList:
    squaredList.append(i*i)

print(squaredList)


#This can also be done as 
squaredList=[i*i for i in myList]
print(squaredList)