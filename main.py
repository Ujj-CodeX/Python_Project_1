import random

computer = random.choice([-1,0,1])
user_int = int(input("enter your Choice (1,0,-1) = "))



dict2={1:"Snake",0:"Water",-1:"gun"}

user=user_int

print(f"Your choice is {dict2[user]} and Computer has choosed {dict2[computer]}" )

if(computer == user):
    print("Its a draw cutee 🐍💧🔫")
else:
    if (user == 1  and computer==0):
        print("You win 🐍💧🔫")
    elif (user == 0  and computer==1):
        print("You lose! Snake drinks water 🐍💧")
    elif (user == 0  and computer==-1):
       print("You win! Water drowns gun 💧🔫")
    elif (user == -1  and computer==0):
       print("You loose! Water drowns gun 💧🔫")
    elif (user == -1  and computer==1):
        print("You win! Gun kills snake 🔫🐍")

    elif (user == 1  and computer==-1):
        print("You Loose! Gun kills snake 🔫🐍")

    else:
        print("Choose correct Response🔫🐍")


    
    
    
    
    