def main():
    try:
        a=int(input("Enter number:"))
        print(a)
        return
    
    except Exception as e:
        print(e)
        return    

    finally:
        print("I am inside finally block it will run no matter what it is")

main()