numbers=[12,2,35,8,9,66,34]
fruits=["orange", "apple", "bananna"]

fruits.remove("apple")
print(fruits)

numbers.pop(1)
print(numbers)

numbers.pop()
print(numbers)

fruits.clear()
print(fruits)

thislist = ["apple", "banana", "cherry"]
i = 0
while i < len(thislist):
  print(thislist[i])
  i = i + 1

print("")

thislist2 = ["apple", "banana", "cherry"]
for i in range(len(thislist)):
  print(thislist2[i])

print("")

thislist3 = ["apple", "banana", "cherry"]
[print(x) for x in thislist3]
