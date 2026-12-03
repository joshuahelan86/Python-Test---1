print("============ NUMBER GUESSING GAME =============")

guess = int(input("Enter your guess: "))
game = True
attempts = 1

while attempts <= 5:
    secret = 27


    if guess <= 5: print("Ice Cold!")
    elif guess <= 10 and guess > 5: print("Cold!")
    elif guess <= 20 and guess > 10: print("Warm!")
    elif guess <= 35 and guess > 20: print("Warm!")
    elif guess <= 40 and guess > 35: print("Cold!")
    else: print("Ice Cold!")

    if guess != 27: attempts += 1
    else: print("You win! The secret number was: ", secret)

    if attempts == 5:
        print("You Lost! The secret number was: ", secret)



