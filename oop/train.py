from random import randint
class Train:
    def __init__(self,trainNo):
        self.trainNo=trainNo

    def Book(self,frm,to):
        print(f"Tickket is booked in train No {self.trainNo} form {frm} to {to} ")

    def getStatus(self):
        print(f"Train No {self.trainNo} is running on time")

    def getFare(self,frm,to):
        print(f"The ticket fare from train No {self.trainNo} from {frm} to {to} is {randint(500,600)}")


p1=Train(89008)
p1.Book("Lahore","Sahiwal")
p1.getStatus()
p1.getFare("Lahore","Sahiwal")