import random
#set scores
score1 = 0
score2 = 0

#functions
def diceroll():
    global total
    dice1 = random.randint(1,6)
    dice2 = random.randint(1,6)
    total = dice1 + dice2
    return total


def check(score):
    if (score % 2) == 0:
        score = score + 10
        print("you have 10 bonus points")
    else:
        print("odd number alert!! 5 points deducted")
        score = score - 5
        print("player 1 has ", score, "points")
    if score < 0:
        print("Score is below 0, game over.")
        exit()
    else:
       print("score above 0, you can continue") 
    return score
def double():
    if dice1 == dice2:
        print("You rolled a double, you get another roll!")
        


print("Welcome to the most basic dice roll game ever")
user = input("Enter username: ")
password = input("Enter password: ")
if user == "Supremecommander" and password == "sector45":
    print("player 1 rolls after u press enter and then player 2 rolls automatically after also TW: jumpscare")
    input()
    for i in range(5):    
        total = diceroll()

        #idk what this part is coz sir did it but it works ig
        print("You rolled a total of:" ,total)
        total = check(total)
        score1 = score1 + total

        #ME
        print("ok now PLAYER 2")
        total = diceroll()

        #idk what this part is coz sir did it but it works ig
        print("You rolled a total of:" ,total)
        total = check(total)
        score2 = score2 + total
else:
    print("invalid credentials")
    exit()
    


        
    
    
