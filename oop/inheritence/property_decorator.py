class Employ:
    a=1
    @classmethod
    def show(slf):
        print(f"The class attribte of a is {slf.a}")
    @property
    def name(self):
        return f"{self.fname} {self.lname}"
    @name.setter
    def name(self,value):
        self.fname=value.split(" ")[0]
        self.lname=value.split(" ")[1]    

e=Employ()
e.a= 98
e.show()

e.name="Malik Shahwaiz"
print(f"First name: {e.fname}  \nLast name: {e.lname}")

