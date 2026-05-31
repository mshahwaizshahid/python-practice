class Vector:
    def __init__(self,x,y,z):
        self.x=x
        self.y=y
        self.z=z
    def __add__(self,other):
        return Vector(self.x+other.x , self.y+other.y ,self.z+other.z)
    def __mul__(self,other):
        return Vector(self.x*other.x , self.y*other.y ,self.z*other.z)
    def __str__(self):
        return f" {self.x}i + {self.y}j + {self.z}k"
    
v1=Vector(1,2,3)    
v2=Vector(7,4,5)    
v3=Vector(8,6,9)
print(f" Addiction :{v1+v3}")
print(f" Multiplication :{v2*v3}")