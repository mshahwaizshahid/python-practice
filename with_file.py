f= open("file.txt")
print(f.readlines())
f.close()


# same can be writhen as using with statemanet liek this 

with open("file.txt") as f:
    print(f.readlines())
#you dont have to explicitly close file