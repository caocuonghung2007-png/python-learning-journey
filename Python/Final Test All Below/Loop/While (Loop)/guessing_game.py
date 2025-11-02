secret_number = 7
running = True
while running == True:
    
    guess = int(input("Guess a number (1-10): "))
    if guess == secret_number:
        print("You got it! You're a genius!")
        running = False

    elif guess < secret_number:
        print("Too low. Try again")

    else:
        print("Too high. Try again")