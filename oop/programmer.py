class Programmar:
    company="Microsoft"
    def __init__(self,name,salary,lang,pin):
        self.name=name
        self.salary=salary
        self.pin=pin
        self.lang=lang

programmer1=Programmar("Shahwaiz",75000,"Python",5300)
print(f"Name: {programmer1.name}\nSalaray: {programmer1.salary}\nProgramming Language: {programmer1.lang}\nPincode: {programmer1.pin}\nCompany:{programmer1.company}")   
print("")
programmer2=Programmar("Naeem",85000,"Java",5301)
print(f"Name: {programmer2.name}\nSalaray: {programmer2.salary}\nProgramming Language: {programmer2.lang}\nPincode: {programmer2.pin}Company:\nCompany: {programmer2.company}")        