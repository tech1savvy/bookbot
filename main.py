from stats import get_num_words, get_chars_count


def get_book_text(file_path):
    with open(file_path) as f:
        file_content = f.read()
        return file_content


def main():
    book_text = get_book_text("./books/frankenstein.txt")
    num_word = get_num_words(book_text)
    print(f"Found {num_word} total words")

    char_counts = get_chars_count(book_text)
    print(char_counts)


main()
