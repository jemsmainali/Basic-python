import random

def game():
    options = ["rock", "paper", "scissor"]

    while True:
        try:
            user = input("Enter rock, paper, or scissor: ").lower().strip()

            if user not in options:
                raise ValueError("Invalid choice! Please enter only rock, paper, or scissor.")

            computer = random.choice(options)

            print(f"You chose: {user}")
            print(f"Computer chose: {computer}")

            if user == computer:
                print("It's a tie!")
            elif (user == "paper" and computer == "rock") or \
                 (user == "scissor" and computer == "paper") or \
                 (user == "rock" and computer == "scissor"):
                print("You win!")
            else:
                print("Computer wins!")

        except ValueError as e:
            print(e)
            continue

        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print("Thanks for playing!")
            break

game()
