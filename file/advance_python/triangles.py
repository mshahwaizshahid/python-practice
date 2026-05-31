n=int(input("Enter Number "))
for i in range(1,n+1):
    print(" ".join(str(x) for x in range(1,i+1)))


print("------Next------")
for i in range(n,0,-1):
    print(" ".join(str(x) for x in range(1,i+1)))

print("------Next------")

for i in range(1,n+1):
    spaces=" "*(n-i)
    numbers=" ".join(str(x) for x in range(1,i+1))
    print(spaces+numbers)
