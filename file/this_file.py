# #copy file is cerated with same content 
# with open("file/this.txt") as f:
#     content=f.read()

# with open("file/this_copy.txt","w") as f:
#     f.write(content)    


    #2 files checking

with open("file/this.txt") as f:
    content1=f.read()


with open("file/poem.txt") as f:
    content2=f.read()

if (content1==content2):
    print("Yes, Thse files are identifcal")
else:
    print("No, Thes files are not identical")      

    #wipe_out content of file

with open("file/this_copy.txt","w") as f:
    f.write("")               