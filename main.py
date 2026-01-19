from stats import get_num_words, get_chars_count, sort_chars_count


def get_book_text(file_path):
    with open(file_path) as f:
        file_content = f.read()
        return file_content


def main():
    print("============ BOOKBOT ============")

    book_name = "frankenstein"
    print(f"Analyzing book found at books/{book_name}.txt...")

    book_text = get_book_text(f"./books/{book_name}.txt")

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
