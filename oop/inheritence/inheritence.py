class Employ():
    company= "Devsin"
    name="Shahwaiz"
    def showLanguage(self):
        print(f"The name of the employ is {self.name} and the company is  {self.company} ")


class Programmer(Employ):
    language="Python" 
    def getLangiage(self):
        print(f"He is best in {self.language} language")


e=Programmer()
e.showLanguage()
e.getLangiage()
