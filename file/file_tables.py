#generate tables foe 2 to 20 and save it in folder name tables as tabele_n.txt format for  
def generatetable(n):
    table=""
    for i in range(1,11):
        table+=f"{n}*{i}={n*i}\n"
    with open(f"file/tables/table_{n}.txt","w") as f:
        f.write(table)

for i in range(2,21):
    generatetable(i)            
