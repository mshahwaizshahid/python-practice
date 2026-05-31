class Employ:
    a=12
    @classmethod    # class method is bound to class not the object of class and used to make class method
    def show(cls):
        print(f"The value of class attribiute  {cls.a}")

e=Employ()
e.a=89        
e.show()        #it will show a=12 not a=89 becuase of class method        