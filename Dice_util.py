import random 

#Simiple dice roller program i made to practice match case statements in python


def is_dice(Dice):
     match Dice:
        case "D20":
            return print(f"The D20 rolls {random.randint(1,21)}")
        case "D6":
            return print(f"The D6 Rolls {random.randint(1,7)}")
        case _ :
            return print("That is not a die")


is_dice(input("please select a die (D20/D6): "))

