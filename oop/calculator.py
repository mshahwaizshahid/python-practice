#calculate class to find square cube and square root of  number
class Calculator:
    def __init__(self,n):
        self.n=n
        
    def square(self):
        print(f"Th square of {self.n} = {self.n*self.n}")
    def cube(self):
        print(f"Th cube of {self.n} = {self.n*self.n*self.n}")    

    def squareroot(self):
        print(f"The square root of {self.n} = {self.n**(1/2)}")
    @staticmethod #object ka inrance attribute ko access nai krna is liya use kiya is ;iya self hata diya
    def greet():
        print("Asslam o Alikum !")

        
        
num=int(input("Enter number: "))    
a=Calculator(num)
a.greet()
a.square()
a.cube()
a.squareroot()

print("") 
num=int(input("Enter number: ")) 

b=Calculator(num)
b.greet()
b.square()
b.cube()
b.squareroot()
