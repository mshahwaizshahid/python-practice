
prase1="Make a lot of money"
prase2="buy now"
prase3="subscribe this"
prase4="click this"

message= input("Enter your message:")

if(prase1 in message) or (prase2 in message) or( prase3 in message) or (prase4 in message):
    print("Spam message")
else:
    print("Not spam message")   


    # user name lenth find
user_name=input("Enter User Name :")
if(len(user_name)>10):
    print("length is greater than 10")
elif(len(user_name)==10):
    print("length is 10") 
else:
    print("Length is less than 10")      


    #  name present in list or not


nameList=["Shahwaiz","Ali","Hassan","Hussain"]
names=input("Enter name: ")
if(names in nameList):
    print("Name is present in list")
else:
    print("Name is not present")    


# check if post is takng about shahwaiz 

msg=input("Enter your message ")
if("Shahwaiz".lower() in msg.lower()):
    print("Taking about shahwaiz: ")
else:
    print("Not taking about shahwaiz: ")    