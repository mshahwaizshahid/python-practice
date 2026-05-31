import random
computer=random.choice([1,-1,0])
youstr=input("Enter your choice [snake= s , water= w , gun= g]:  ")
youdict={"s":1,"w":-1,"g":0}
reversedict={1:"Snake",-1:"Water",0:"Gun"}

you= youdict[youstr]

print(f"You choose: {reversedict[you]}\nComputer choose: {reversedict[computer]}")

if(computer==you):
    print("This is Draw")
else:
    # if(computer==1 and you==-1):   2   
    #     print("You loose")
    # elif(computer==1 and you==0): 1
    #     print("You win") 
    # elif(computer==-1 and you==1): -2
    #     print("You win")
    # elif(computer==-1 and you==0):  -1
    #     print("You loose")
    # elif(computer==0 and you ==1):  -1
    #     print("You loose")
    # elif(computer==0 and you ==-1):  1
    #     print("You win")
    # else:
    #     print("Something wrong")

    
     # this logic is short and written on basis of (computer-you) values 
     if ((computer-you)==2  or (computer-you)==-1):
          print("You Loose ")
     else:
          print("You Win") 
    

#alternatice logic
  
