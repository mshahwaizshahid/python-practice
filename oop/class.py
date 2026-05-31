class Employ:
    salary=120000      #This is class attribute
    languauge="Python"
shahwaiz=Employ()
shahwaiz.name="M.Shahwaiz Shahid"     #This is instance/object attribute
print(f"Name:{shahwaiz.name}, Salary: {shahwaiz.salary}, Language: {shahwaiz.languauge}")    

ali=Employ()
ali.name="Muhammad Ali"
ali.languauge="JavaScript"   #instance attribute have preferance ver class attribute
print(f"Name:{ali.name}, Salary: {ali.salary}, Language: {ali.languauge}")    




class Student:
    Batch="FA22-BCS-A"
    
std1=  Student()
std1.name="M.Shahawiz"
std1.reg=49 
print(f"Name:{std1.name},Regestration No. {std1.reg},Batch: {std1.Batch}") 