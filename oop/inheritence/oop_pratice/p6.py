class Vector:
    def __init__(self,l):
        self.l =l
    def __len__(self):
        return len(self.l)
    
v1=Vector([1,2,3])    
v2=Vector([7,4,5])    
v3=Vector([7,6,9])

print(len(v3))