from random import randint
from time import sleep
def playgame():
    print("rock,")
    sleep(0.5)
    print("paper,")
    sleep(0.5)
    print("siccor,")
    sleep(0.5)
    user=str(input("shoot  (rock or paper or siccor) : "))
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
        c= "siccor"
    if usera== 0 and compa ==0:
        print("draw")
        r =1
    elif usera == 0 and compa== 1:
        print("computer won!")
        r=2
    elif usera == 0 and compa== 2:
        print("you won!")
        r=0
    elif usera == 1 and compa== 0:
        print("you won!")
        r=0
    elif usera == 1 and compa== 1:
        print("draw!")
        r=1
    elif usera == 1 and compa== 2:
        print("computer won!")
        r=2
    elif usera == 2 and compa== 0:
        print("computer won!")
        r=2
    elif usera == 2 and compa== 1:
        print("you won!")
        r=0
    else: 
        print("draw")
        r=1

    if r ==0:
        result = "you won"
    elif r == 1:
        result = ("draw")
    else:
        result=("computer won")
    print(f"you chose : {user}\ncomputer chose:{c}\nresult : {result}")
name = input("Hello There!, What's Your Name : ")

print(f"Hello , {name}")
a = str(input("do you want to play the game ? (yes or no)"))
aa = a.lower()
if aa =="yes":
    playgame()
    
else :
    s= False
    print("see you!")
    exit()
ans = input("do you wanna play more (yes or no): ")

if ans == "yes":
    playgame()
else:
    print("bye")