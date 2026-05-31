a={
    "Shahwaiz":98,
    "Ali":89,
    "Zain":76,
    "marks":["Azan",2,3,"Shahid",6,7]

}

emptyDict={}  #empty dictionary

print(a)
print(a.items())
print(a.keys())
print(a.update({"Shahwaiz":99, "Huzaifa":67}))
print("Updated Dictory",a)

print(a.get("shahwaiz")) #Prints None
#print(a["shahwaiz"])   #Give error 


print("It is value of key:",a.pop("Ali"))
print("Last item is ",a.popitem())
print(a.clear)

newDict=a.copy()
print(newDict)

keys = ["a", "b", "c"]
d = dict.fromkeys(keys, 0)
print(d)  # {'a': 0, 'b': 0, 'c': 0}
