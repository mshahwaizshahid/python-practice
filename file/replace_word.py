#replace word
word="Donky"
with open("file/donky.txt","r") as f:
    content=f.read()
contentNew=content.replace(word,"######")

with open("file/donky.txt","w") as f:
    f.write(contentNew)


  #  replace list of word

words=["Donky","bad","gadha",]
with open("file/donky.txt","r") as f:
    content=f.read()
for word in words:
    content=content.replace(word,"#"*len(word))

with open("file/donky.txt","w") as f:
    f.write(content)

