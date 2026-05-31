class Num:
    def __init__(self,n):
        self.n=n

    def __add__(self,num):
        return self.n + num.n    
    
n=Num(89)
m=Num(11)
print(n+m)    