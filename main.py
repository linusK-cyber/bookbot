from stats import count_words, char_count, sorter
import sys

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def main():
    if len(sys.argv) < 2 | len(sys.argv) > 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    file_location = sys.argv[1]
    greeting = f"============ BOOKBOT ============\nAnalyzing book found at {file_location}\n----------- Word Count ----------"
    print(greeting)
    print(count_words(get_book_text(file_location)))
    print("--------- Character Count -------")
    character_count = sorter(char_count(get_book_text(file_location)))
    for value in character_count:
        if value["char"].isalpha():
            print(f"{value["char"]}: {value["num"]}")
    print("============= END ===============")

main()