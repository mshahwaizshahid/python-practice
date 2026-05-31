class Employ:
    a="Ali is Employ"
class Programmer(Employ):
    b="Ali is also a programmer"
class Manager(Programmer):
    c="Ali is also a Manager"

m=Manager()
print(m.a, m.b,m.c)ArithmeticError 


e=Employ()
print(e.a)
#print(e.b)  # b is not attibute of Employ() it will not work

p=Programmer()
print(p.a,p.b)
#print(p.c)  # c is not attribute of Programmer() so it will not work