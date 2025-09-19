from random import randint
from time import sleep


name = input("Hello There!, What's Your Name : ")       
print(f"Hello , {name}")
a = str(input("do you want to play the game ? (yes or no) : "))
aa = a.lower()

playedgames = 0
userscore = 0
compscore = 0
draws = 0

if aa == "yes":
    playedgames+=1 
else :
    print("see you!")
    exit()

while (playedgames>=1):
    print("rock")
    sleep(0.5)
    print("paper")
    sleep(0.5)
    print("scissor")
    sleep(0.5)
    user=str(input("shoot  (rock or paper or scissor) : "))
    if user =="rock":
        usera = 0
    elif user == "paper":
        usera = 1
    else :
        usera = 2

    compa =randint(0,2)
    if compa ==0:
        c = "rock"
    elif compa==1:
        c= "paper"
    else:
            c= "scissor"
    if compa == usera:
        print("draw")
        r=1
        draws +=1
    elif usera == 0 and compa== 1 or usera == 1 and compa==2 or usera == 2 and compa== 0:
        print("computer won!")
        r=2
        compscore +=1
    else:
        print("you won!")
        r=0
        userscore +=1

    if r ==0:
        result = "you won"
        
    elif r == 1:
        result = ("draw")
    else:
        result=("computer won")
        
    print(f"you chose : {user}\ncomputer chose:{c}\nresult : {result}")
    sleep(0.5)
    ant = input(f"you wanna play again or scorecard (yes = play again or no = scorecard) : ")
    if ant == "yes":
        playedgames +=1
    else:
        print(f"total Games Played : {playedgames}\nyour wins : {userscore}\ncomputer wins : {compscore}\ntotal draws : {draws} ")

        playedgames = 0    
