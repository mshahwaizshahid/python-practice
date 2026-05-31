import random
def game():
    score=random.randint(1,50)
    with open("highscore.txt") as h:
        highscore= h.read()
        if(highscore !=""):
            highscore=int(highscore)
        else:
            highscore=0

    print("You are playing game:")
    print(f"Your Score: {score}")
    if(score>highscore):
         with open("highscore.txt","w") as h:
             h.write(str(score))
        
        #Write this high svore to the file
    return score
game()
