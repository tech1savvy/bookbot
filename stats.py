def get_num_words(text):
    lines = text.split("\n")

    count = 0
    for line in lines:
        words = line.split()
        count += len(words)
    return count
