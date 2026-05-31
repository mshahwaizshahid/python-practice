class Employ:
    salary=120000      #This is class attribute
    languauge="Python"
    def getinfo(self):
        print(f"The language is {self.languauge} and salary is {self.salary}")

    @staticmethod   #now greet() will not take self as argument
    def greet():
        print("Good Morning")    

    def __init__(self, name,salary,language): #dunder method it will automaticaly called when created
        self.name=name
        self.salary=salary
        self.languauge=language

        print("This will automaticaly called")    



# shahwaiz=Employ()
# shahwaiz.name="M.Shahwaiz Shahid"     #This is instance/onject attribute
# shahwaiz.greet()
# print(shahwaiz.name, shahwaiz.salary, shahwaiz.languauge)
# shahwaiz.getinfo()  
# #upper is same as Emply.getinfo(shahwaiz) and argument shahwaiz is not valid or accepted    



naeem=Employ("Naeem",76000,"Java")
print(naeem.name, naeem.salary, naeem.languauge)