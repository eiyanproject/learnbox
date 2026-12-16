def word_counts(text):
    counts = {}
    for raw in text.split():
        word = raw.lower().strip(".,!?;:")
        if word:  # a "word" made only of punctuation strips to ""
            # get(word, 0) covers the first time a word turns up.
            counts[word] = counts.get(word, 0) + 1
    return counts


def invert(d):
    result = {}
    for key, value in d.items():
        result[value] = key
    return result


def group_by_first_letter(words):
    groups = {}
    for word in words:
        # The key is lower-case, but the word itself keeps its spelling.
        groups.setdefault(word[0].lower(), []).append(word)
    return groups


def common_friends(a, b):
    # Sets drop duplicates and & keeps what both have; sorted() gives a list.
    return sorted(set(a) & set(b))
