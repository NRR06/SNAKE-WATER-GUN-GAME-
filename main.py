"""
1 for snake
-1 for water 
0 for gun
"""

import random

computer = random.choice([-1,0,1])
youstr = input("Enter your choise: ")
youDict = {"s":1, "w":-1, "g":0}
reverseDict = {1:"Snake", 0:"Gun", -1:"Water"}

you = youDict[youstr]

# By now we have 2 numbers, you and computer

print(f"You Choose {reverseDict[you]}\nComputer choose {reverseDict[computer]}")

if(computer==you):
    print("It's a Draw")

else:
    if(computer==-1 and you==1):
        print("You Win !")
    
    elif(computer==-1 and you==0):
        print("You Lost !")
    
    elif(computer== 1 and you==0):
        print("You Win !")
    
    elif(computer== 1 and you==-1):
        print("You Lost !")
    
    elif(computer== 0 and you==-1):
        print("You Win !")

    elif(computer== 0 and you==1):
        print("You Lost !")
    
    else:
        print("Something went wrong")