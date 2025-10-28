import random

options = ['rock', 'paper', 'scissors']

player_score = 0
computer_score = 0
rounds = 3

print("Rock, Paper, Scissors Best of 3!\n")

for i in range(rounds):
    print(f"\nRound {i+1}  Pick an option:")
    print("1. rock\n2. paper\n3. scissors")

    player_choice = input("Your choice: ").lower()

    while player_choice not in ['1', '2', '3', 'rock', 'paper', 'scissors']:
        player_choice = input("Please enter 1, 2, 3 or rock/paper/scissors: ").lower()

    if player_choice == '1':
        player_choice = 'rock'
    elif player_choice == '2':
        player_choice = 'paper'
    elif player_choice == '3':
        player_choice = 'scissors'


    computer_choice = random.choice(options)
    print(f"\nComputer picked: {computer_choice}")

    if player_choice == computer_choice:
        print("It's a tie!")
    elif (
        (player_choice == 'rock' and computer_choice == 'scissors') or
        (player_choice == 'paper' and computer_choice == 'rock') or
        (player_choice == 'scissors' and computer_choice == 'paper')
    ):
        print("You win this round!")
        player_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

    print(f"Score: You {player_score} - {computer_score} Computer")

    print("\nFinal Results:")
    if player_score > computer_score:
        print("You won the game!")
    elif player_score < computer_score:
        print("The computer won the game!")
    else:
        print("It's an overall tie!")