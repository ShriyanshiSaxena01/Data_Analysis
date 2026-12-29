import random


def game_win(computer, user):
    # return None if it's a tie
    if computer == user:
        return None

    # check all possibilities when computer chose s
    elif computer == 's':
        if user == 'w':
            return False
        elif user == 'g':
            return True

    # check all possibilities when computer chose w
    elif computer == 'w':
        if user == 'g':
            return False
        elif user == 's':
            return True

    # check all possibilities when computer chose g
    elif computer == 'g':
        if user == 's':
            return False
        elif user == 'w':
            return True

random_number = random.randint(1, 3)


print("Computer chose: snake(s) , water(w) , gun(g)")
if random_number == 1:
    computer ="s"
elif random_number == 2:
    computer ="w"
else:
    computer ="g"

user= input("Enter your choice: snake(s) , water(w) , gun(g): \n").lower()


result = game_win(computer, user)  #result is a variable that will hold the return value of the game_win function. The game_win function takes two arguments: computer and user, which represent the choices made by the computer and the user, respectively. The function will determine the winner based on the rules of the game and return a value indicating whether the user won, lost, or tied.


print(f"Computer chose {computer} and user chose {user}. Result: {result}")
if result is None:
    print("It's a tie!")
elif result:
    print("You win!")       
else:
    print("You lose!")