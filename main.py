from stats import get_num_words


def get_book_text(file_path):
    with open(file_path) as f:
        file_content = f.read()
        return file_content


def main():
    book_text = get_book_text("./books/frankenstein.txt")
    num_word = get_num_words(book_text)
    print(f"Found {num_word} total words")


main()
