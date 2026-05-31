import os

# Specif the dictoney ypu want to list 
dictonery_path = '/'

#List all files and dictnories in the specified path 
contents= os.listdir(dictonery_path)

#Print each file and dictory
for item in contents:
    print(item)