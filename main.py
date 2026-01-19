def get_book_text(file_path):
    with open(file_path) as f:
        file_content = f.read()
        return file_content


def count_words(text):
    lines = text.split("\n")

    count = 0
    for line in lines:
        words = line.split()
        count += len(words)
    return count


def main():
    book_text = get_book_text("./books/frankenstein.txt")
    num_word = count_words(book_text)
    print(f"Found {num_word} total words")


main()
