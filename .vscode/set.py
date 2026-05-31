s=set()  #Empty set and don't use s={}  becz  it will creat empty dictonary

#No elemt will be repeated in set it will be count once 

setExp= {12,56,87,4,33,76,46,87,12,"Shahwaiz"} 
print(setExp)


#Methods of Set

setExp.add(49)
print(setExp,type(setExp))

setExp.remove(87)   #Removes elemt error if not found
print(setExp)

setExp.discard(2344)  #Removes element no error if not found
print(setExp)


setExp.pop()  # Removes randaon elemet
print("Random element removed:",setExp)

setExp.clear()
print(setExp)

#Operations of set

s1={12,45,65,87,99,4,3}
s2={1,2,3,4,5}


print("Union of s1 and s2:",s1.union(s2))
print("Intersection of s1 and s2:",s1.intersection(s2))
print("Differnce of s1 and s2:",s1.difference(s2))
print("Symmetric Difference of s1 and s2:",s1.symmetric_difference(s2)) #Elements in s1 or s2 but not both.

#Subset & Superset Checks

a = {1, 2}
b = {1, 2, 3, 4}

print(a.issubset(b))  # True if all elements of A are in B
print(b.issuperset(a))  # True if A contains all elements of B
print(b.isdisjoint(a))  # True if sets have no common elements.
print("3,4 is subset of a",{3,4}.issubset(a))
print("3,4 is subtset of b",{3,4}.issubset(b))



