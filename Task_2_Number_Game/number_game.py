import random
def play_game():

    secret_number = random.randint(1, 100)
    attempts = 0

    print("\n================================")
    print("       GUESS THE NUMBER")
    print("================================")

    print("I have selected a number between 1 and 100.")
    print("Try to guess the number!")

    while True:

        try:
            guess = int(input("\nEnter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess < secret_number:
                print("Too Low! Try a Higher Number.")

            elif guess > secret_number:
                print("Too High! Try a Lower Number.")

            else:
                print("\nCongratulations! You guessed correctly!")
                print("The secret number was:", secret_number)
                print("Total Attempts:", attempts)
                break

        except ValueError:
            print("Invalid input! Please enter a number.")

def main():

    while True:

        play_game()

        choice = input("\nDo you want to play again? (yes/no): ").strip().lower()

        if choice != "yes":
            print("\nThank you for playing!")
            break

if __name__ == "__main__":
    main()