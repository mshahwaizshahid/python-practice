class Employ():
    company= "Devsin"
    name="Shahwaiz"
    def intro(self):
        print(f"The name of the employ is {self.name} and the company is  {self.company} ")

class Status():
    designation="Data Scientist"
    def EStatus(self):
        print(f"He is working as {self.designation}")

class Programmer(Employ,Status):
    language="Python" 
    def getLangiage(self):
        print(f"He is best in {self.language} language")


e=Programmer()
e.intro()
e.getLangiage()
e.EStatus()
