logo = '''
                        ---------------------
                         )               /
                         )--------------(
                         )--------------(  ...................
                         )--------------(  .....................
                         )--------------(  .......................
                         )--------------(  .....................
                         )--------------(  ...................
                         )--------------(
                         )--------------(
                         )--------------(
                        / --------------- \\
                       / ----------------- \\
                      / ------------------- \\

'''

print(logo)
print("Welcome to the Secret Auction Program!")



secret_auction = {}
finish = ""

while finish != False:
    name = input("What is your name?: ")
    bid = int(input("What's your bid?: $"))
    secret_auction[name] = bid
    answer = input("Are there any other bidder? Type Yes or No \n").lower()
    print("\n" * 100)


    if answer == 'no' :
        finish = False
        max = 0 
        winner = ""
        for bid in secret_auction:
            
            if secret_auction[bid] > max :
                max = secret_auction[bid]
                winner = bid
        print(f"The winner is {winner} with bid of {max}")

    