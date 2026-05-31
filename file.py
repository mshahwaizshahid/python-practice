f=open("file.txt")
data= f.read()
print(data)
f.close()

d=open("file.txt")
# lines=d.readlines()
# print(lines,type(lines))


#reads single line
# line1=d.readline()
# print("Line 1: ",line1)
# line2=d.readline()
# print("Line 2 :",line2)
# line3=d.readline()
# print("Line 3 :",line3)




funline=d.readline()
while(funline != ""):
    print(funline)
    funline=d.readline()
f.close()    
