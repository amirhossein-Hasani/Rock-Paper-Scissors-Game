from datetime import datetime
import random

true_list = ['rock', 'paper', 'scissors']
game_type = ['PVP','PVE']

def timer_decorator(func):
    def wrapper(*args, **kwargs):
        start_time = datetime.now()
        result = func(*args, **kwargs)
        end_time = datetime.now()
        elapsed_time = end_time - start_time
        print('Time elapsed (hh:mm:ss.ms) {}'.format(elapsed_time))
        return result
    return wrapper

def determine_winner(player1_choice, player2_choice):
    player1_index = true_list.index(player1_choice)
    player2_index = true_list.index(player2_choice)

    if player1_index == player2_index:
        return 'It\'s a tie! Both chose the same.'

    elif player2_index == (player1_index + 1) % len(true_list):
        return f"Player 1 Loss! {player2_choice} beats {player1_choice}."

    else:
        return f"Player 1 wins! {player1_choice} beats {player2_choice}."

@timer_decorator
def play_game():

    type_choice = input('you want play PVP or PVE?\n> ').upper()

    while type_choice not in game_type:
        print('Invalid choice! Please select from PVE or PVP')
        type_choice = input('you want play PVP or PVE?\n> ').upper()

    if type_choice == game_type[0]:

        player1_choice = input('Player 1, choose your move (rock, paper, or scissors):\n> ').lower()
        while player1_choice not in true_list:
            print("Invalid choice! Please select from 'rock', 'paper', or 'scissors'.")
            player1_choice = input('Player 1, please enter a valid option:\n> ').lower()


        player2_choice = input('Player 2, choose your move (rock, paper, or scissors):\n> ').lower()
        while player2_choice not in true_list:
            print("Invalid choice! Please select from 'rock', 'paper', or 'scissors'.")
            player2_choice = input('Player 2, please enter a valid option:\n> ').lower()

    else:

        player1_choice = input('Player 1, choose your move (rock, paper, or scissors):\n> ').lower()
        while player1_choice not in true_list:
            print("Invalid choice! Please select from 'rock', 'paper', or 'scissors'.")
            player1_choice = input('Player 1, please enter a valid option:\n> ').lower()

        player2_choice = random.choice(true_list)
        # player2_choice = (list(set(true_list))[0])
        print(f'The robot peaked {player2_choice}')

    game_result = determine_winner(player1_choice, player2_choice)
    return game_result

def play_again():
    while True:
        again = input("Thank you again for using this Game, would you like to try again? Please type y for yes or n for no\n>").lower()
        if again not in {"y", "n"}:
            print("please enter valid input")
            continue
        elif again == "n":
            print("Thank you, bye!")
            break
        elif again == "y":
            final_result = play_game()
            print(final_result)

result_of_first_game = play_game()
print(result_of_first_game)
play_again()