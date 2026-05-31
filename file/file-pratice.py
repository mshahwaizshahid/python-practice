f=open("poem.txt")
content= f.readline()
if("Twinkle" in content):
    print("The word Twinkle is present in the content")
else:
    print("the word Twinkle is not present in the content")  
f.close()      