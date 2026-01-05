from stats import *
import sys

def get_book_text(path):
    str1 = ""
    with open(path) as f:
        str1 = f.read()
    
    return str1


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    content = get_book_text(book_path)
    num_words = get_word_count(content)
    char_dict = get_char_count(content)
    sorted_count = sorted_char_dict(char_dict)

    print("============ BOOKBOT ============\nAnalyzing book found at books/frankenstein.txt...\n----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for i in sorted_count:
        if i["char"].isalpha():
            print(f"{i["char"]}: {i["num"]}")
    print("============= END ===============")

main()
