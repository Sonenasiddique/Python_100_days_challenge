# Welcome To Number Guessing Game!
# Think Of A Number Between 1 And 100 .

import random

select_int = random.randint(1,100)
user_turn =print("Enter Your Guess ")

while(user_turn != select_int):
    for i in range(0,7):
        user_turn = int(input())
        if(user_turn > select_int):
            print("Guess Small Number ")
        elif(user_turn < select_int):
            print("Guess Large Number") 
        else:
            print("you Guess it right  congrats!")
            break
    print("Sorry Your Guessing Limit Is Over ")
    break

    