def count_words(string):
    num_words = len(string.split())
    return f"Found {num_words} total words"

def char_count(string):
    dictionary = {}
    new_string = string.lower()
    for char in new_string:
        if char in dictionary:
            dictionary[char] += 1
        else:
            dictionary[char] = 1
    return dictionary

def sorter(letter_dictionary):
    list_to_sort = []
    for k in letter_dictionary:
        list_to_sort.append({"char" : k, "num" : letter_dictionary[k]})
    list_to_sort.sort(reverse=True, key=helperFunc)
    return list_to_sort

def helperFunc(items):
    return items["num"]
