import sys
from stats import get_num_words, get_chars_count, sort_chars_count


def get_book_text(file_path):
    with open(file_path) as f:
        file_content = f.read()
        return file_content


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")

    book_text = get_book_text(book_path)

    print("----------- Word Count ----------")
    num_word = get_num_words(book_text)
    print(f"Found {num_word} total words")

    char_counts = get_chars_count(book_text)
    sorted_char_counts_list = sort_chars_count(char_counts)
    print("--------- Character Count -------")
    for char, count in sorted_char_counts_list:
        if char.isalpha():
            print(f"{char}: {count}")

    print("============= END ===============")


main()
