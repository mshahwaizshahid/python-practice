class Employ:
    def __init__(self):
        print("Constructor of Employ")
    a="Ali is Employ"

class Programmer(Employ):
    def __init__(self):
        print("Constructor of programmer")
    b="Ali is also a programmer"
    
class Manager(Programmer):
    def __init__(self):
        super().__init__()                 
        print("Constructor of Manager")
    c="Ali is also a Manager"

m=Manager()
print(m.a, m.b,m.c)


e=Employ()
print(e.a)
#print(e.b)  # b is not attibute of Employ() it will not work

p=Programmer()
print(p.a,p.b)
#print(p.c)  # c is not attribute of Programmer() so it will not work