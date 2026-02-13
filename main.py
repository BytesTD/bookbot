#!/usr/bin/python3

import sys

from stats import count_characters, count_words, get_book_text, sorted_dictionary_list


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    file_path = sys.argv[1]

    book_text = get_book_text(file_path)
    word_count = count_words(file_path)
    character_count = count_characters(file_path)
    sorted_list = sorted_dictionary_list(file_path)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file_path}...")
    print("----------- Word Count ----------")
    print(f" Found {word_count} total words")
    print("--------- Character Count -------")
    for dict in sorted_list:
        print(f"{dict['char']}: {dict['num']}")
    print("============= END ===============")
    # print(sys.argv)


main()
