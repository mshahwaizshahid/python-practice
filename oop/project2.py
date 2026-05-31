import random
a= random.randint(1,100)
n=-1
guesses=1

while(a!=n):
    n=int(input("Guess the number: "))
    if(a>n):
        print("Greater number please!")
    elif(a<n):
        print("Lower number please!")    
        
    guesses+=1
print(f"You have guess number {a} correctly in {guesses} attemps, Congratulations! ")