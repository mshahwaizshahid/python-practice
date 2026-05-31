def http_status(status):
    match status:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        case 500:
            return "Internal server error"
        case _:
            return "Unknown status" 

print(http_status(404))   


#merge dictonary

dict1={"Shahwaiz",49}
dict2={"Ali",54}
merge=dict1 | dict2
print(merge) 