a=  (1,54,"shahwaiz",4,"Ali",4)

print(type(a))
print(a)
print("Slicing in tuple",a[0:2])

#methods of tuple
numbers=(12,4,55,67,87,786,4,9,234,49,12,12)
count= numbers.count(12)
print("Count speciic Nunber:",count)
print("Maximun number in tuple:",max(numbers))
print("Minimun number in tuple:",min(numbers))
print("Sum number in tuple:",sum(numbers))
print("Sorted tuple:",sorted(numbers))
print("Number checked in tuple:",49 in numbers)

concatenated= a+numbers
print("Tuple Concatenated:",concatenated)

repeated= a*3
print("Tuple repeated:",repeated)


b= a.count(4)
print("Numbers Counted:",b)

c= a.index("Ali")
print("Index of number:",c)
