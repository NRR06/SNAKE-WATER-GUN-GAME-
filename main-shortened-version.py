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
    if((computer - you) == -1 or (computer - you) == 2 ):
        print("You Lose!")
    
    else:
        print("You Win!")



"""

if(computer==-1 and you==1): # (computer - you) = -1-1 = -2
        print("You Win !")
    
    elif(computer==-1 and you==0): # (computer - you) = -1-0 = -1
        print("You Lost !")
    
    elif(computer== 1 and you==0): # (computer - you) = 1-0 = 1
        print("You Win !")
    
    elif(computer== 1 and you==-1): # (computer - you) = 1-(-1) = 2
        print("You Lost !")
    
    elif(computer== 0 and you==-1): # (computer - you) = 0-(-1) = 1
        print("You Win !")

    elif(computer== 0 and you==1): # (computer - you) = 0-1 = -1
        print("You Lost !")

"""


# The above logic is written on the basis of the value of (computer-you).

# Note: This way the loc(line of code) decreases but readability also decrease, you have to mention comments to understand it.