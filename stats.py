def get_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()
        return file_contents

def count_words(file_path):
    file_contents = get_book_text(file_path)
    word_count = len(file_contents.split())
    return word_count

def count_characters(file_path):
    word_list = get_book_text(file_path).lower().split()
    character_dict = dict()
    for word in word_list:
        for character in word:
            if character not in character_dict:
                character_dict[character] = 0
            character_dict[character] += 1
    return character_dict

def sort_on(items):
    return items["num"]

def sorted_dictionary_list(file_path):
    char_dict = count_characters(file_path)
    list_of_dict = list()

    for key in char_dict:
        if key.isalpha():
            list_of_dict.append({"char": key, "num": char_dict[key]})

    list_of_dict.sort(reverse=True, key=sort_on)

    return list_of_dict
