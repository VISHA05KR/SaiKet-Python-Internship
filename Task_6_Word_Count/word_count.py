import os
import re
from collections import Counter

FILE_NAME = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "sample.txt"
)

def analyze_file():

    try:

        with open(FILE_NAME, "r", encoding="utf-8") as file:

            content = file.read()

        total_characters = len(content)

        total_lines = len(content.splitlines())

        words = re.findall(r"\b[\w']+\b", content.lower())

        total_words = len(words)

        word_frequency = Counter(words)

        print("\n================================")
        print("       WORD COUNT ANALYSIS")
        print("================================")

        print("\nTotal Words:", total_words)

        print("Total Lines:", total_lines)

        print("Total Characters:", total_characters)

        print("\n===== MOST FREQUENT WORDS =====")

        if word_frequency:

            for word, count in word_frequency.most_common(5):

                print(f"{word}: {count}")

        else:

            print("No words found in the file.")

        print("\nAnalysis completed successfully!")

    except FileNotFoundError:

        print("Error: File not found!")

    except OSError as error:

        print("File error:", error)
if __name__ == "__main__":

    analyze_file()