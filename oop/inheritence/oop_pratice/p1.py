class TwoDVector:
    def __init__(self,i,j):
        self.i=i
        self.j=j

    def show(self):
        print(f"The vactor is {self.i}i + {self.j}j")    


class ThreeDVector(TwoDVector):
    def __init__(self,i,j,k):
        super().__init__(i,j)
        self.k=k

    def show(self):
        print(f"The vector is {self.i}i + {self.j}j + {self.k}k") 

a=TwoDVector(6,7)
b=ThreeDVector(9,6,4)
a.show()
b.show()           