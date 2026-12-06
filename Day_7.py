# Hanhman Game challenge 
stages = ['''
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |

''', '''
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |

''', '''
  +---+
  |   |
  O   |
 /|\\  |
      |
      |

''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |

''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |

''', '''
  +---+
  |   |
  O   |
      |
      |
      |

''', '''
  +---+
  |   |
      |
      |
      |
      |

''']



logo = '''
 _                                             
| |                                            
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
| '_ \\ / _` | '_ \\ / _` | '_ ` _ \\ / _` | '_ \\ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\\__,_|_| |_|\\__,_|_| |_| |_|\\__,_|_| |_|
'''


import random
print(logo)

lives = 6
word_list = ["python", "computer", "keyboard", "mouse", "laptop", "hangman", "developer"]

choose_word = random.choice(word_list)
# Uncomment it if want to check the choose word in case if your guess is getting wrong again and again 
#print(choose_word)


placeholder = ""
word_len = len(choose_word)

for i in range(word_len):
    placeholder += "_"
print(placeholder)


game_over = False

correct_letter = []


while not  game_over:
 display=""  
 Guess = input("Enter your Guess Letter ").lower()
  
 for letter in choose_word:
        if letter == Guess:
            display += letter
            correct_letter.append(letter)
            
        elif letter in correct_letter:
            display += letter
        else :
            display +="_"

 print(display)

 if Guess not in choose_word:
          lives -= 1
          if lives == 0:
           game_over = True
           print("You Lose !")
  
 if "_" not in display:
         game_over=True
         print("You Win!")

 
 print(stages[lives])

  


        

