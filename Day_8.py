# Day 8 coding challenge 

logo = """           
 ,adPPYba, ,adPPYba, ,adPPYba, ,adPPYba, ,adPPYba, 8b,dPPYba,  
a8"     "" a8"     "" a8"     "" a8"     "" a8"     "" 88P'   "Y8  
8b         8b         8b         8b         8b         88          
"8a,   ,aa "8a,   ,aa "8a,   ,aa "8a,   ,aa "8a,   ,aa 88          
 `"Ybbd8"' `"Ybbd8"' `"Ybbd8"' `"Ybbd8"' `"Ybbd8"' 88          

 ,adPPYba, 88 8b,dPPYba, 88,dPPYba,  ,adPPYba, 8b,dPPYba,  
a8"     "" 88 88P'    "8a 88P'   "Y8 a8"     "" 88P'   "Y8  
8b         88 88       d8 88         8b         88          
"8a,   ,aa 88 88b,   ,a8" 88         "8a,   ,aa 88          
 `"Ybbd8"' 88 88`YbbdP"'  88          `"Ybbd8"' 88          
              88                                  
              88                                  
"""
print(logo)

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']



def encrypt(message_text,shift_count):
    cipher_text=""
    for letter in message_text:
        shifted_pos = alphabet.index(letter)+ shift_count
        shifted_pos %= len(alphabet)
        cipher_text += alphabet[shifted_pos]
    print(f"Here is your encoded message {cipher_text}")

#encrypt(message_text=text,shift_count=shift)



def decrypt(message_text,shift_count):
    output_text = ""
    for letter in message_text:
        shifted_pos = alphabet.index(letter) - shift_count
        shifted_pos %= len(alphabet)
        output_text += alphabet[shifted_pos]
    print(f"Here is your decode message {output_text}")

#decrypt(message_text=text,shift_count=shift)
decision = True



def ceaser(message_text,shift_count,choose):
    if choose == "encrypt":
      encrypt(message_text=text,shift_count=shift)
    else :
     decrypt(message_text=text,shift_count=shift)
    
      
while  decision != False:
 direction = input("Do You want to  encrypt or decrypt your message  for encode type  encrypt and for decode type decrypt\n").lower()
 text = input("Type your message\n").lower()
 shift = int(input("Type the shift number\n"))
 if text not in alphabet :
    decision = False
    print("Sorry Symbols and digit are not include in ours ceaser cipher coding")


 ceaser(message_text=text,shift_count=shift,choose=direction)
 final_message = input("Are you want to repeat the process type yes for start and no for end\n").lower()
 if final_message == "no":
    decision = False
    print("Good bye")
