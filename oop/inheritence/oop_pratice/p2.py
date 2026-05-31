class Animals:
    def show(self):
        print("Animals are creature of ALLAH")
 

class Pets(Animals):
    def petShow(self):
        print("This is Pet Animal")

    


class Dog(Pets):   
    @staticmethod 
    def Brak():
        print("Bhow Bhow")
            
a=Dog()
a.show()
a.petShow()
a.Brak()