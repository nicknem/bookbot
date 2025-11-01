def count_words(text):
    words = text.split()
    num_words = len(words)
    return num_words

def count_characters(text):
    text = text.lower()
    characters = list(text)
    character_count = {}
    for c in characters:
        if c not in character_count:
            character_count.update({c: 1})
        elif c in character_count:
            character_count[c] += 1
    return character_count

def sort_on(items):
    return items["num"]

def sort(dictionary):
    result = []
    for character in dictionary:
        new_dic = {
            "char": character,
            "num":dictionary[character]
        }
        result.append(new_dic)
    # we need to sort the list by the value of "num" of each dictionary
    result.sort(reverse=True, key=sort_on)
    return result


