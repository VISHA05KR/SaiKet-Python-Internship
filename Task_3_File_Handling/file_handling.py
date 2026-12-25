import os

FILE_NAME = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "sample.txt"
)
def read_file():

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            content = file.read()

            print("\n===== FILE CONTENT =====")
            print(content)

    except FileNotFoundError:
        print("Error: File not found!")

    except OSError as error:
        print("File error:", error)

def find_word():

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            content = file.read()

        word = input("Enter the word to find: ").strip()

        if not word:
            print("Search word cannot be empty!")
            return

        count = content.count(word)

        if count > 0:
            print(f"'{word}' found {count} time(s).")
        else:
            print(f"'{word}' was not found.")

    except FileNotFoundError:
        print("Error: File not found!")

    except OSError as error:
        print("File error:", error)
        
def replace_word():

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            content = file.read()

        old_word = input("Enter the word to replace: ").strip()

        if not old_word:
            print("Search word cannot be empty!")
            return

        new_word = input("Enter the new word: ")

        if old_word not in content:
            print("Word not found in the file!")
            return

        modified_content = content.replace(old_word, new_word)

        with open(FILE_NAME, "w", encoding="utf-8") as file:
            file.write(modified_content)

        print("Word replaced successfully!")
        print("Modified content saved to the file.")

    except FileNotFoundError:
        print("Error: File not found!")

    except OSError as error:
        print("File error:", error)

def main():

    while True:

        print("\n==============================")
        print("     BASIC FILE HANDLING")
        print("==============================")

        print("1. Read File")
        print("2. Find Word")
        print("3. Replace Word")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            read_file()

        elif choice == "2":
            find_word()

        elif choice == "3":
            replace_word()

        elif choice == "4":
            print("Thank you for using File Handling Application!")
            break

        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()