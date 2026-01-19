def get_num_words(text):
    return len(text.split())


def get_chars_count(text):
    chars = {}
    for char in text.lower():
        if char in chars:
            chars[char] += 1
        else:
            chars[char] = 1
    return chars


def sort_chars_count(chars_count):
    # {"a":"kiwi"} # dict
    # [("a","kiwi")] # list
    chars_count_list = list(chars_count.items())

    def get_value(item):
        _, value = item
        return value

    chars_count_list.sort(key=get_value, reverse=True)
    return chars_count_list
