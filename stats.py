

def word_count(text):
    return len(text.split())

def char_count(text):
    chars = {}
    lowered = text.lower()
    for char in lowered:
        if char not in chars:
            chars[char] = 1
        else:
            chars[char] += 1

    return chars

def sort_on(item):
    return item["num"]

def sort_characters(chars):
    char_list = [{"char": char, "num": count} for char, count in chars.items()]
    char_list.sort(key=sort_on, reverse=True)
    return char_list

