# #fimds python in file
# with open("file/donky.txt","r") as f:
#     content=f.read()
# if ("Python".lower() in content):
#     print("Python is present in file")
# else:
#     print("Python is not present in file")

#   # line number in which python is present


with open("file/donky.txt",) as f:
    lines=f.readlines()
lineno=1
for line in lines:
    if("Python" in line):
        print(f"Yes present and line numner: {lineno}") 
        break
    lineno+=1   
else:      
     print("No python is not present")    

