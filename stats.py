def get_word_count(string):
    string_list = string.split()
    return len(string_list)

def get_char_count(string):
    lower_string = string.lower()
    char_dict = dict()
    for ch in lower_string:
        if ch == " ":
            pass
        else:
            if ch in char_dict:
                char_dict[ch] += 1
            else:
                char_dict[ch] = 1

    return char_dict

def sort_on(items):
    return items["num"]

def sorted_char_dict(char_dict):
    items = list()
    
    for k in char_dict:
        items.append({"char": k, "num":char_dict[k]})

    items.sort(reverse=True, key=sort_on)
    return items
