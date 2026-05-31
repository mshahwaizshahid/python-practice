#table using loop in reverse order
n=int(input("Enter number ofr table: "))
for i in range(1,11):
    print(f"{n}*{11-i} = {n*(11-i)}")

    """

    logic 

    1   10      11-1=10   
    2    9      11-2=9
    3    8      11-3=8
    4    7  
    5    6    or 11-i
    6    5
    7    4
    8    3
    9    2
    10   1
    """