import random
def play_game():
    lucky_number= random.randint(1,100)
    while True:
        user_number=int(input("Enter a number between 1 to 100: "))
        if user_number==lucky_number:
            print("You won the game")
            break
        elif user_number<lucky_number:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")
    print("Game over!!!")
play_game()